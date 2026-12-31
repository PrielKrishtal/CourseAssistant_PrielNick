import asyncio

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import AIMessage
from langchain.mcp import MCPAdapter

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

test_prompts = [
    "Which courses am I taking?",
    "Add the course Ethics, lecturer Dr. David Shtatter, 2 credits",
    "Add an assignment 'Homework 1' to the Ethics course, due 15.1, weight 10",
    "Add the course Ethics again",
    "Add an assignment 'Exercise 1' to the Operating Systems course, due 20.1, weight 5",
    "What do I need to submit in the coming month?",
]


def print_tool_calls(messages: list) -> None:
    """Print the tools the agent called, in order."""
    count = 1
    for message in messages:
        if isinstance(message, AIMessage):
            for tool_call in message.tool_calls:
                print(f"{count}. {tool_call['name']} {tool_call['args']}")
                count += 1

async def main() -> None:
    async with MCPAdapter("http://localhost:8001/mcp") as adapter:
         tools = await adapter.list_tools()
         agent = create_agent(
            model=MODEL,
            tools=tools,
            system_prompt=SYSTEM_PROMPT,
        )
         for prompt_text in test_prompts:
             print(f"\nUser: {prompt_text}")
             result = await agent.ainvoke(
                 {"messages": [{"role": "user", "content": prompt_text}]}
             )
             print("Order of tool calling:")
             print_tool_calls(result["messages"])
             print(f"LLM: {result['messages'][-1].content}")



if __name__ == "__main__":
     asyncio.run(main())
    
