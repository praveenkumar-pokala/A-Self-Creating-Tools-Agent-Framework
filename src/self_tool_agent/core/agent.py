from typing import List, Dict, Any
import json
import logging

from ..llm.client import LLMClient
from .tool_model import ToolRegistry
from .tool_creator import ToolCreator

logger = logging.getLogger(__name__)

class DynamicToolAgent:
    """Agent that allows the model to create and call tools via meta tools."""

    def __init__(self, llm: LLMClient, registry: ToolRegistry, creator: ToolCreator) -> None:
        self.llm = llm
        self.registry = registry
        self.creator = creator
        self.messages: List[Dict[str, Any]] = []

    def add_system_message(self, content: str) -> None:
        self.messages.append({"role": "system", "content": content})

    def handle_user_input(self, user_text: str, max_steps: int = 6) -> str:
        self.messages.append({"role": "user", "content": user_text})

        for step in range(max_steps):
            logger.info("Agent step %d", step + 1)
            resp = self.llm.call_with_meta_tools(self.messages)

            if resp["type"] == "assistant_final":
                content = resp["content"]
                self.messages.append({"role": "assistant", "content": content})
                return content

            if resp["type"] == "tool_call":
                tool_name = resp["tool_name"]
                tool_args = resp["tool_args"]
                logger.info("Model requested tool '%s' with args=%s", tool_name, tool_args)

                if tool_name == "create_python_tool":
                    tool_output = self._handle_create_python_tool(tool_args)
                elif tool_name == "call_registered_tool":
                    tool_output = self._handle_call_registered_tool(tool_args)
                else:
                    tool_output = json.dumps(
                        {"status": "error", "message": f"Unknown meta tool '{tool_name}'"},
                        ensure_ascii=False,
                    )

                self.messages.append({
                    "role": "tool",
                    "name": tool_name,
                    "content": tool_output,
                })
                continue

        fallback = "I reached the maximum number of reasoning steps for this request."
        self.messages.append({"role": "assistant", "content": fallback})
        return fallback

    def _handle_create_python_tool(self, tool_args: Dict[str, Any]) -> str:
        try:
            result = self.creator.create_tool_from_args(tool_args)
            return json.dumps(result, ensure_ascii=False)
        except Exception as exc:
            logger.exception("Error while creating tool")
            return json.dumps({"status": "error", "message": str(exc)}, ensure_ascii=False)

    def _handle_call_registered_tool(self, args: Dict[str, Any]) -> str:
        tool_name = args["tool_name"]
        tool_args = args.get("args", {})

        tool = self.registry.get(tool_name)
        if tool is None:
            return json.dumps(
                {"status": "error", "message": f"Tool '{tool_name}' not found"},
                ensure_ascii=False,
            )

        try:
            result = tool.fn(tool_args)
            return json.dumps({"status": "ok", "result": result}, ensure_ascii=False)
        except Exception as exc:
            logger.exception("Error while executing tool '%s'", tool_name)
            return json.dumps({"status": "error", "message": str(exc)}, ensure_ascii=False)
