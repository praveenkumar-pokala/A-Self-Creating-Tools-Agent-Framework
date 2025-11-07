import logging

from self_tool_agent.config import AppConfig
from self_tool_agent.logging_utils import setup_logging
from self_tool_agent.llm.client import LLMClient
from self_tool_agent.core.tool_model import ToolRegistry
from self_tool_agent.core.sandbox import CodeSandbox
from self_tool_agent.core.tool_creator import ToolCreator
from self_tool_agent.core.agent import DynamicToolAgent

SYSTEM_PROMPT = (
    "You are a coding oriented assistant that can create and call tools to solve user tasks. "
    "You have two meta tools available: 'create_python_tool' and 'call_registered_tool'. "
    "Use them when it is helpful. "
    "When creating a tool, write clean Python that defines the function named 'run' which accepts "
    "a single argument 'args: dict' and returns JSON serializable output. "
    "Prefer to create tools that are reusable rather than one off scripts."
)

def main() -> None:
    setup_logging(logging.INFO)
    config = AppConfig.from_env()
    llm = LLMClient(config)
    registry = ToolRegistry()
    sandbox = CodeSandbox()
    creator = ToolCreator(sandbox, registry)
    agent = DynamicToolAgent(llm, registry, creator)
    agent.add_system_message(SYSTEM_PROMPT)

    print("=== Self Creating Tools Agent ===")
    print("Type 'exit' to quit.\n")

    while True:
        try:
            user_text = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if user_text.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        reply = agent.handle_user_input(user_text)
        print("Agent:\n" + reply + "\n")

if __name__ == "__main__":
    main()
