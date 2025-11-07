from self_tool_agent.core.tool_model import ToolRegistry, Tool

def test_tool_registry_basic():
    reg = ToolRegistry()

    def dummy(args):
        return args

    t = Tool(name="dummy", description="test tool", fn=dummy)
    reg.register(t)

    fetched = reg.get("dummy")
    assert fetched is not None
    assert fetched.name == "dummy"
    assert fetched.fn({"x": 1}) == {"x": 1}
