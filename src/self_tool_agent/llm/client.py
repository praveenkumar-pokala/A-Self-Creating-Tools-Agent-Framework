from typing import List, Dict, Any
from openai import OpenAI

from ..config import AppConfig
from .toolspecs import META_TOOLS

class LLMClient:
    """Thin wrapper around OpenAI Responses API for our meta tools protocol."""

    def __init__(self, config: AppConfig):
        self.config = config
        self.client = OpenAI(api_key=config.openai_api_key)

    def call_with_meta_tools(self, messages: List[Dict[str, Any]]) -> Dict[str, Any]:
        response = self.client.responses.create(
            model=self.config.model_name,
            input=messages,
            tools=[{"type": "function", "function": spec} for spec in META_TOOLS],
        )

        # Simplified view of the Responses API
        content_item = response.output[0].content[0]

        if content_item.type == "tool_call":
            tool_call = content_item.tool_call
            return {
                "type": "tool_call",
                "tool_name": tool_call.function.name,
                "tool_args": tool_call.function.arguments,
            }

        text = getattr(content_item, "text", str(content_item))
        return {"type": "assistant_final", "content": text}
