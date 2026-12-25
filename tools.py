import json 
from pathlib import Path
from datetime import date

DATA_DIR = Path(__file__).parent / "data"

def _load_json(filename: str) -> list:
    """Read a JSON file from the data folder and return its content."""
    path = DATA_DIR / filename
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def _save_json(filename: str, data: list) -> None:
    """Write data to a JSON file in the data folder."""
    path = DATA_DIR / filename
    with open(path, "w", encoding="utf-8") as f: # "with" opens, closes and handles file and exeptions by himself. Dont need try\excpet.
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_course(name: str, lecturer: str, credits: int) -> str: 
    """Add a new course. Use when the user asks to add or register a course."""
    filename: str = "courses.json"
    courses = _load_json(filename)
    courses.append({"name": name, "lecturer": lecturer, "credits": credits})
    _save_json(filename, courses)
    return f"OK: Course {name} successfully added."

def add_assignment(course_name: str, title: str, due_date: str, weight: int) -> str:
    """Add a new assignment. Use when the user asks to add new assignment.
    due_date must be YYYY-MM-DD.
    """
    try:
        date.fromisoformat(due_date)
    except ValueError:
        return "Error: due_date must be in YYYY-MM-DD format."

    filename: str = "assignments.json"
    assignments = _load_json(filename)
    assignments.append({"course": course_name, "title": title, "due": due_date, "weight": weight})
    _save_json(filename, assignments)
    return f"OK: Assignment for a course {course_name} successfully added."



