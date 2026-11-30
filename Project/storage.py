
import json
from pathlib import Path
from student_class import StudentClass

DATA_FILE = Path(__file__).parent / "data.json"


# Save classes and grades
def save_data(classes):
    data = []

    for student_class in classes:
        data.append({
            "name": student_class.name,
            "credits": student_class.credits,
            "grades": student_class.grades
        })

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# Load saved classes and grades
def load_data():
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    classes = []

    for item in data:
        student_class = StudentClass(
            item["name"],
            item["credits"]
        )

        student_class.grades = item["grades"]
        classes.append(student_class)

    return classes
