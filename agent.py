import asyncio
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
import sys
from pathlib import Path

load_dotenv()

SYSTEM_PROMPT = (
    "You are a helpful course management assistant for students. "
    "You help students keep track of their courses, assignments, deadlines and notes. "
    "Use the tools to answer. "
    "Do not add a course that already exists. "
    "Do not add an assignment to a course that does not exist. "
    "Before adding a course or an assignment, call get_courses and check the course list."
)

MODEL = "claude-sonnet-4-6"


SERVER_CONFIG = {
    "mcpServers": {
        "courses": {
            "command": sys.executable,                          
            "args": [str(Path(__file__).parent / "mcp_server.py"), "stdio"],
        }
    }
}


async def main() -> None:
    async with MCPAdapter(SERVER_CONFIG) as adapter: 
        tools = await adapter.list_tools()
        agent = create_agent(
            model=MODEL,
            tools=tools,
            system_prompt=SYSTEM_PROMPT,
        )

        history = []
        while True:
            user_text = input("\nUser Input: ")
            if user_text == "exit":
                break

            history.append({"role": "user", "content": user_text})
            print(f"Messages sent to the agent: {len(history)}")
            result = await agent.ainvoke({"messages": history})
            history = result["messages"]

            print(f"LLM: {result['messages'][-1].content}")


if __name__ == "__main__":
    asyncio.run(main())
