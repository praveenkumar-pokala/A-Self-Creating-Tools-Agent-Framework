from self_tool_agent.core.sandbox import CodeSandbox

def test_sandbox_exec_basic():
    sandbox = CodeSandbox()
    ns = sandbox.exec_code("x = 1 + 2")
    assert ns["x"] == 3
