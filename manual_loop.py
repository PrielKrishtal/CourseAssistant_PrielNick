import anthropic
from dotenv import load_dotenv
from httpx2 import get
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


response = client.messages.create(
    model=MODEL,
    max_tokens=1000,
    tools=TOOLS,
    messages=[{"role": "user", "content": "Which courses am i taking?"}],
)




print(response.stop_reason)
print(response.content)