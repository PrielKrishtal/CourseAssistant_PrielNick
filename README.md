# Course Assistant, Part 1

A terminal assistant for courses, assignments and notes. You talk to it in plain language, and it uses Python tools to read and update JSON files.

Authors: Priel Krishtal, Nick Kaltia

## Setup

Python 3.13. From the project folder:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create `.env` with your key. Do not commit this file:

```
ANTHROPIC_API_KEY=your-key-here
```

## How to run

Always activate the environment first:

```bash
source .venv/bin/activate
```

Check the tools directly:

```bash
python tools.py
```

This changes `data/*.json`. Put the files back:

```bash
git restore data/
rm -f data/notes.json
```

Run the manual tool-calling loop:

```bash
python manual_loop.py
```

Run the LangChain agent. It sends the six stage 3 requests and prints the tools it used:

```bash
python agent.py
```

## Data

- `data/courses.json` and `data/assignments.json` are the starting data.
- `data/notes.json` is created by `add_note` and is not stored in git.
- Do not edit the JSON files by hand.
- To restore the starting data: `git restore data/`
