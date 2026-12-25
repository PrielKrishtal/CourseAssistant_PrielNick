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
    with open(path, "w", encoding="utf-8") as f:     # "with" always closes the file, even on error, but does not catch the error
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_course(name: str, lecturer: str, credits: int) -> str: 
    """Add a new course. Use when the user asks to add or register a course."""
    if not name:
        return "Error: Course name can't be empty."
    if not lecturer:
        return "Error: Lecturer can't be empty."
    if credits < 0:
        return "Error: Credits can't be negative."
    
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
        parsed_date: date = date.fromisoformat(due_date)
    except ValueError:
        return "Error: Date must be in YYYY-MM-DD format."

    if not course_name:
        return "Error: Course name can't be empty."
    if not title:
        return "Error: Assignment title can't be empty."
    if weight < 0 or weight > 100:
        return "Error: Weight must be between 0-100."

    filename: str = "assignments.json"
    assignments = _load_json(filename)
    assignments.append({"course": course_name, "title": title, "due": parsed_date.isoformat(), "weight": weight})
    _save_json(filename, assignments)
    return f"OK: Assignment for a course {course_name} successfully added."

def add_note(course_name: str, note: str) -> str:
    """Save a note about a course. Use when the user asks to write down or remember something about a course."""
    if not course_name:
        return "Error: Course name can't be empty."
    if not note:
        return "Error: Note can't be empty."
    filename: str = "notes.json"
    notes = _load_json(filename)
    notes.append({"course": course_name, "note": note})
    _save_json(filename, notes)
    return f"OK: Note successfully added for a course {course_name}."

