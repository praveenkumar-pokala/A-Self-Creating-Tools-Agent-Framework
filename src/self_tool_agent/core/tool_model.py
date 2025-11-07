from dataclasses import dataclass
from typing import Callable, Dict, Any, Optional

@dataclass
class Tool:
    name: str
    description: str
    fn: Callable[[Dict[str, Any]], Any]

class ToolRegistry:
    def __init__(self) -> None:
        self._tools: Dict[str, Tool] = {}

    def register(self, tool: Tool) -> None:
        if tool.name in self._tools:
            raise ValueError(f"Tool '{tool.name}' already exists")
        self._tools[tool.name] = tool

    def get(self, name: str) -> Optional[Tool]:
        return self._tools.get(name)

    def list_names(self) -> Dict[str, str]:
        return {name: tool.description for name, tool in self._tools.items()}
