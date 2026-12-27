import csv
import json
import os
from pathlib import Path

from student import Student

DATA_FILE = Path("students.json")
SUBJECT_COUNT = 5


def save_students(students):
    """Save student records safely to JSON."""

    data = [
        {
            "name": student.name,
            "rollnum": student.rollnum,
            "marks": student.marks
        }
        for student in students
    ]

    temp_file = DATA_FILE.with_name(DATA_FILE.name + ".tmp")

    try:
        with temp_file.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)
            file.flush()
            os.fsync(file.fileno())

        os.replace(temp_file, DATA_FILE)

        print("Student records saved successfully.")
        return True

    except (OSError, TypeError, ValueError) as error:
        print("Error saving records:", error)

        try:
            if temp_file.exists():
                temp_file.unlink()
        except OSError:
            pass

        return False


def load_students():
    """Load and validate student records from JSON."""

    if not DATA_FILE.exists():
        print("No existing student records found.")
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

    except json.JSONDecodeError as error:
        print("Invalid JSON file:", error)
        return []

    except OSError as error:
        print("Could not read records:", error)
        return []

    if not isinstance(data, list):
        print("Invalid data: expected a list.")
        return []

    students = []
    used_roll_numbers = set()

    for index, item in enumerate(data, start=1):

        if not isinstance(item, dict):
            print(f"Invalid record #{index}.")
            return []

        name = item.get("name")
        rollnum = item.get("rollnum")
        marks = item.get("marks")

        valid_name = isinstance(name, str) and bool(name.strip())

        valid_roll = (
            isinstance(rollnum, int)
            and not isinstance(rollnum, bool)
            and rollnum > 0
        )

        valid_marks = (
            isinstance(marks, list)
            and len(marks) == SUBJECT_COUNT
            and all(
                isinstance(mark, int)
                and not isinstance(mark, bool)
                and 0 <= mark <= 100
                for mark in marks
            )
        )

        if not (valid_name and valid_roll and valid_marks):
            print(f"Invalid student data in record #{index}.")
            return []

        if rollnum in used_roll_numbers:
            print(f"Duplicate roll number: {rollnum}")
            return []

        used_roll_numbers.add(rollnum)

        students.append(
            Student(name.strip(), rollnum, marks)
        )

    print(f"Loaded {len(students)} student record(s).")
    return students

def export_to_csv(students):
    if not students:
        print("No student records to export.")
        return

    try:
        with open("students.csv", "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Name", "Roll Number",
                "Subject 1", "Subject 2", "Subject 3",
                "Subject 4", "Subject 5",
                "Percentage", "Grade"
            ])

            for student in students:
                writer.writerow([
                    student.name,
                    student.rollnum,
                    *student.marks,
                    round(student.calculate_per(), 2),
                    student.get_grade()
                ])

        print("Records exported successfully to students.csv")

    except OSError as error:
        print("Error exporting records:", error)
