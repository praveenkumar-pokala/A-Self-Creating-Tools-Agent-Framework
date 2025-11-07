from typing import Dict, Any

class CodeSandbox:
    """Very small and opinionated sandbox for executing model generated Python code."""

    def __init__(self) -> None:
        allowed_builtins = {
            "abs": abs,
            "min": min,
            "max": max,
            "sum": sum,
            "len": len,
            "range": range,
        }
        self._globals = {"__builtins__": allowed_builtins}

    def exec_code(self, code: str) -> Dict[str, Any]:
        local_ns: Dict[str, Any] = {}
        exec(code, self._globals, local_ns)
        return local_ns
