import anthropic
from dotenv import load_dotenv
from tools import get_assignments, get_courses, get_today

load_dotenv()

MODEL = "claude-sonnet-4-6"
client = anthropic.Anthropic()

TOOLS = [
    {
        "name": "get_assignments",
        "description": "Return all assignments of a course. Use when the user asks about a specific course.",
        "input_schema": {
            "type": "object",
            "properties": {"course_name" : {"type": "string"}},
            "required": ["course_name"]
        },
    },
    {
        "name": "get_courses",
        "description" : "Return all courses. Use when the user asks which courses they have, or to find the exact name of a course.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "get_today",
        "description" : "Return today's date as YYYY-MM-DD. Use when the user gives a date without a year, or says things like today or next week.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
]

TOOL_FUNCTIONS = {
    "get_today": get_today,
    "get_courses": get_courses,
    "get_assignments": get_assignments,
}

def run_tool(name: str, args: dict) -> str:
    """Run the tool that the LLM asked for and return its result as text."""
    selected_tool = TOOL_FUNCTIONS[name]
    result = selected_tool.invoke(args)
    return str(result)


def run_loop (user_text: str) -> None:
    """Call the LLM and run the tools it asks for until it gives a final answer."""
    messages = [{"role": "user", "content": user_text}]
    llm_calls = 0
    total_tokens = 0

    while True:
        response = client.messages.create(
            model=MODEL,
            max_tokens=1000,
            tools=TOOLS,
            messages=messages
        )
        llm_calls += 1
        total_tokens += response.usage.input_tokens
        print(f"Round {llm_calls}: stop reason :{response.stop_reason}, input tokens: {response.usage.input_tokens}")

        if response.stop_reason != "tool_use":
            break

        messages.append({"role": "assistant", "content": response.content})
        tool_results = []

        for block in response.content:
            if block.type == "tool_use":
                print(f"   Tool: {block.name} {block.input}")
                result = run_tool(block.name, block.input)
                tool_results.append({"type": "tool_result", "tool_use_id": block.id, "content": result})
        
        messages.append({"role": "user", "content": tool_results})

    print(f"LLM: {response.content[0].text}")
    print(f"LLM calls: {llm_calls}, total input tokens: {total_tokens}")

if __name__ == "__main__":
    run_loop("Which courses am I taking?")
    print("-----------------------------------------------")
    run_loop("How many assignments do I have in total, across all courses?")


