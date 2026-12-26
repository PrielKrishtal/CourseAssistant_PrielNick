import json 
from pathlib import Path
from datetime import date, timedelta
from langchain_core.tools import tool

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
    with open(path, "w", encoding="utf-8") as f:     
        json.dump(data, f, ensure_ascii=False, indent=2)

@tool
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
    for course in courses:
        if course["name"] == name:
            return f"Error: Course '{name}' already exists."
    
    courses.append({"name": name, "lecturer": lecturer, "credits": credits})
    _save_json(filename, courses)
    return f"OK: Course {name} successfully added."

@tool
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

    course_found = False
    courses = _load_json("courses.json")
    for course in courses:
        if course["name"] == course_name:
            course_found = True
            break

    if not course_found:
        return f"Error: Course '{course_name}' doesn't exist."
    
    filename: str = "assignments.json"
    assignments = _load_json(filename)
    assignments.append({"course": course_name, "title": title, "due": parsed_date.isoformat(), "weight": weight})
    _save_json(filename, assignments)
    return f"OK: Assignment for a course {course_name} successfully added."

@tool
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

@tool
def get_today() -> str:
    """Return today's date as YYYY-MM-DD. Use when the user gives a date without a year, or says things like today or next week."""
    return date.today().isoformat()

@tool
def get_courses() -> list:
    """Return all courses. Use when the user asks which courses they have, or to find the exact name of a course."""
    filename: str = "courses.json"
    courses = _load_json(filename)
    return courses

@tool
def get_assignments(course_name: str) -> list | str:
    """Return all assignments of a course. Use when the user asks about the assignments of a specific course.
    course_name must match an existing course name."""
    if not course_name:
        return "Error: Course name can't be empty."

    course_names = [course["name"] for course in _load_json("courses.json")]
    if course_name not in course_names:
        return f"Error: Course '{course_name}' doesn't exist."

    filename: str = "assignments.json"
    full_assignments_list = _load_json(filename)
    course_assignments = []
    for current_assignment in full_assignments_list: 
        if current_assignment["course"] == course_name:
            course_assignments.append(current_assignment)

    return course_assignments

@tool
def get_upcoming_deadlines(days: int) -> list | str:
    """Return assignments due in the next given number of days. Use when the user asks what is due soon, this week or this month."""
    if days < 0:
        return "Error: Days can't be negative."

    filename: str = "assignments.json"
    start_date = date.today()                    
    end_date = start_date + timedelta(days)  
    assignments = _load_json(filename)
    assignments_in_due_range = []
    for current_assignment in assignments:
        due = date.fromisoformat(current_assignment["due"])
        if start_date <= due <= end_date:
            assignments_in_due_range.append(current_assignment)

    return assignments_in_due_range


if __name__ == "__main__":
    # call and check the read tools
    print(get_today.invoke({}))
    print(get_courses.invoke({}))
    print(get_assignments.invoke({"course_name": "AI-Driven Programming"}))
    print(get_upcoming_deadlines.invoke({"days": 30}))

    # add a course and read it back
    print(add_course.invoke({"name": "Operating Systems", "lecturer": "Dr. Levi", "credits": 4}))
    print(get_courses.invoke({}))

    # other write tools
    print(add_assignment.invoke({"course_name": "Operating Systems", "title": "HW1", "due_date": "2027-01-15", "weight": 10}))
    print(get_assignments.invoke({"course_name": "Operating Systems"}))
    print(add_note.invoke({"course_name": "Operating Systems", "note": "Exam is open book"}))

    # invalid input
    print(get_assignments.invoke({"course_name": "No Such Course"}))
    print(get_upcoming_deadlines.invoke({"days": -1}))
    print(add_assignment.invoke({"course_name": "Operating Systems", "title": "HW2", "due_date": "15.1", "weight": 10}))