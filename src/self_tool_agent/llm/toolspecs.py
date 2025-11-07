CREATE_PYTHON_TOOL_SPEC = {
    "name": "create_python_tool",
    "description": (
        "Create and register a new Python tool. The tool must define a function "
        "`entry_fn_name(args: dict) -> Any`. Use this when existing tools are not enough."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "tool_name": {"type": "string", "description": "Short identifier for the new tool."},
            "description": {"type": "string", "description": "What this tool does, in natural language."},
            "entry_fn_name": {
                "type": "string",
                "description": "Name of the entry function that will be called. Usually 'run'."
            },
            "code": {
                "type": "string",
                "description": (
                    "Python code that defines the function `entry_fn_name(args: dict) -> Any`. "
                    "Assume `args` is a plain JSON like dict."
                ),
            },
        },
        "required": ["tool_name", "description", "entry_fn_name", "code"],
    },
}

CALL_REGISTERED_TOOL_SPEC = {
    "name": "call_registered_tool",
    "description": (
        "Call a previously registered tool by name. Use this after you have created a tool "
        "with create_python_tool."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "tool_name": {"type": "string", "description": "Name of the tool in the registry."},
            "args": {
                "type": "object",
                "description": "Arguments for the tool. This will be passed as a dict to the tool function.",
            },
        },
        "required": ["tool_name", "args"],
    },
}

META_TOOLS = [CREATE_PYTHON_TOOL_SPEC, CALL_REGISTERED_TOOL_SPEC]
