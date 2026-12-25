import json 
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"

def _load_json(filename: str) -> list:
    """Read a JSON file from the data folder and return its content."""
    path = DATA_DIR / filename
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)