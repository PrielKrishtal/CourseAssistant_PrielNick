# Course Assistant, Part 2 (MCP)

## Authors: Priel Krishtal, Nick Kaltia

A terminal assistant for courses, assignments and notes. In Part 1 the tools were inside our agent. In this part they moved to an MCP server, so our agent and Claude Desktop use the same tools and the same JSON files.

## Files

- `mcp_server.py` - the MCP server with the seven tools
- `discover_tools.py` - prints the name, description and schema of every tool
- `mcp_loop.py` - manual tool-calling loop with the Anthropic SDK
- `agent.py` - LangChain agent, a chat with memory
- `data/` - the JSON files the tools read and update
- `screenshots/` - the stage 3 bug and Claude Desktop

## Setup

Python 3.12 or newer. From the project folder:

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows, Git Bash
source .venv/bin/activate       # Mac
pip install -r requirements.txt
```

Create `.env` with your key. Do not commit this file:

```
ANTHROPIC_API_KEY=your-key-here
```

## How to run

Activate the environment in every terminal you open.

**1. Start the server** in the first terminal and leave it running. It listens on port 8001. Stop it with Ctrl+C.

```bash
python mcp_server.py
```

**2. In a second terminal**, list the tools and then run the manual loop. Both need the server from step 1:

```bash
python discover_tools.py
python mcp_loop.py
```

**3. Run the chat.** It does not need step 1, because it starts the server by itself over stdio. Type `exit` to stop.

```bash
python agent.py
```

## Claude Desktop

Open Settings > Developer > Edit Config and add the server with the full paths on your computer:

```json
{
  "mcpServers": {
    "courses": {
      "command": "C:\\path\\to\\project\\.venv\\Scripts\\python.exe",
      "args": ["C:\\path\\to\\project\\mcp_server.py", "stdio"]
    }
  }
}
```

On Mac the command is `/path/to/project/.venv/bin/python`. Quit Claude Desktop completely and open it again.

## Data

- `data/courses.json` and `data/assignments.json` are the starting data.
- `data/notes.json` is created by `add_note` and is not stored in git.
- Do not edit the JSON files by hand.
- To restore the starting data:

```bash
git restore data/
rm -f data/notes.json
```