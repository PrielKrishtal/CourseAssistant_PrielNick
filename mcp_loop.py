import asyncio
from anthropic import Anthropic
from dotenv import load_dotenv
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

load_dotenv()
MODEL = "claude-sonnet-4-6"
client = Anthropic()


async def run_with_mcp(user_message: str):
    async with streamable_http_client("http://localhost:8001/mcp") as (r, w):
        async with ClientSession(r, w) as session:
            await session.initialize()
            mcp_tools = (await session.list_tools()).tools
            tools = [
                {
                    "name": t.name,
                    "description": t.description,
                    "input_schema": t.input_schema,
                }
                for t in mcp_tools
            ]
            messages = [{"role": "user", "content": user_message}]
            while True:
                response = client.messages.create(
                    model=MODEL,
                    max_tokens=1024,
                    tools=tools,
                    messages=messages,
                )

                if response.stop_reason == "tool_use":
                    tool_results = []
                    for block in response.content:
                        if block.type == "tool_use":
                            print(f"Tool: {block.name}")
                            print(f"Params: {block.input}")
                            result = await session.call_tool(block.name, block.input)
                            print(f"Result: {result.content}")
                            result_text = "\n".join(item.text for item in result.content)
                            tool_results.append(
                                {
                                    "type": "tool_result",
                                    "tool_use_id": block.id,
                                    "content": result_text or "No results found.",
                                }
                            )
                    messages.append({"role": "assistant", "content": response.content})
                    messages.append({"role": "user", "content": tool_results})

                else:
                    answer = next(
                        block.text
                        for block in response.content
                        if hasattr(block, "text")
                    )
                    print(f"\nLLM: {answer}")
                    break


if __name__ == "__main__":
    test_prompts = [
        "Which courses am I taking?",
        "What are the assignments in the Data Structures course?",
    ]
    for prompt in test_prompts:
        print(f"\nUser: {prompt}")
        asyncio.run(run_with_mcp(prompt))
