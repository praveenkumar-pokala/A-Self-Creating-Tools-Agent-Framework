from typing import Dict, Any
import logging

from .sandbox import CodeSandbox
from .tool_model import Tool, ToolRegistry

logger = logging.getLogger(__name__)

class ToolCreator:
    """Creates Tool objects from Python code produced by the model."""

    def __init__(self, sandbox: CodeSandbox, registry: ToolRegistry) -> None:
        self.sandbox = sandbox
        self.registry = registry

    def create_tool_from_args(self, args: Dict[str, Any]) -> Dict[str, Any]:
        tool_name = args["tool_name"]
        description = args["description"]
        entry_fn_name = args["entry_fn_name"]
        code = args["code"]

        logger.info("Creating new tool '%s' with entry '%s'", tool_name, entry_fn_name)

        ns = self.sandbox.exec_code(code)

        if entry_fn_name not in ns or not callable(ns[entry_fn_name]):
            raise ValueError(f"Code did not define callable '{entry_fn_name}'")

        fn = ns[entry_fn_name]
        tool = Tool(name=tool_name, description=description, fn=fn)
        self.registry.register(tool)

        return {
            "status": "ok",
            "tool_name": tool_name,
            "description": description,
        }
