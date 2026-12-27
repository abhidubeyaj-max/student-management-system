import csv
import json
import os
from pathlib import Path


DATA_FILE = Path("students.json")
CSV_FILE = Path("students.csv")
SUBJECT_COUNT = 5


class Student:
    def __init__(self, name, rollnum, marks):
        self.name = name
        self.rollnum = rollnum
        self.marks = marks

    def calculate_per(self):
        return sum(self.marks) / len(self.marks) if self.marks else 0.0

    def get_grade(self):
        percentage = self.calculate_per()
        if percentage >= 90:
            return "A"
        if percentage >= 75:
            return "B"
        if percentage >= 60:
            return "C"
        if percentage >= 40:
            return "D"
        return "F"

    def displaydetails(self):
        print("\nStudent name:", self.name)
        print("Student roll number:", self.rollnum)
        print("Marks:", self.marks)
        print(f"Percentage: {self.calculate_per():.2f}%")
        print("Overall grade:", self.get_grade())

    def calculate_grade(self):
        print("\nSubject-wise grades:")
        for index, mark in enumerate(self.marks, start=1):
            if mark >= 90:
                grade = "A"
            elif mark >= 75:
                grade = "B"
            elif mark >= 60:
                grade = "C"
            elif mark >= 40:
                grade = "D"
            else:
                grade = "F"
            print(f"Subject {index}: {mark} - Grade {grade}")

    def isfail(self):
        if any(mark < 40 for mark in self.marks):
            print("Result: Fail (one or more subjects below 40)")
        else:
            print("Result: Pass")

    def calcu_hig_min(self):
        if not self.marks:
            print("No marks available.")
            return
        print("Highest marks:", max(self.marks))
        print("Lowest marks:", min(self.marks))

    def subject_result(self):
        for index, mark in enumerate(self.marks, start=1):
            print(f"Subject {index}: {mark}")

    def overallgrade(self):
        print("Overall grade:", self.get_grade())

    def findnum(self, sub):
        if 1 <= sub <= len(self.marks):
            print(f"Subject {sub} marks:", self.marks[sub - 1])
        else:
            print(f"Invalid subject number. Choose 1-{len(self.marks)}.")

    def changenum(self, sub, score):
        if not 1 <= sub <= len(self.marks):
            print(f"Invalid subject number. Choose 1-{len(self.marks)}.")
            return False
        if not 0 <= score <= 100:
            print("Marks must be between 0 and 100.")
            return False
        self.marks[sub - 1] = score
        return True

    def findpass_sub(self):
        passed = sum(mark >= 40 for mark in self.marks)
        print(f"Total passed subjects: {passed}/{len(self.marks)}")

    def generate_report(self):
        print("\n========== STUDENT REPORT CARD ==========")
        self.displaydetails()
        print("\n---------- SUBJECT-WISE GRADES ----------")
        self.calculate_grade()
        print("\n--------------- PERFORMANCE -------------")
        self.calcu_hig_min()
        self.findpass_sub()
        self.isfail()
        print("=========================================")


def save_students(students):
    """Save all records safely, replacing the JSON file only after a full write."""
    data = [
        {"name": student.name, "rollnum": student.rollnum, "marks": student.marks}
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
    if not DATA_FILE.exists():
        print("No existing student records found. Starting with an empty list.")
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except json.JSONDecodeError as error:
        print(f"Could not load records: students.json contains invalid JSON ({error}).")
        print("The file has been left unchanged.")
        return []
    except OSError as error:
        print("Could not read student records:", error)
        return []

    if not isinstance(data, list):
        print("Invalid data: the top level of students.json must be a list.")
        return []

    students = []
    used_roll_numbers = set()

    for index, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            print(f"Invalid record #{index}: expected an object. No records loaded.")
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
            print(f"Invalid data in student record #{index}. No records loaded.")
            print("Each record needs a name, a positive integer roll number, and")
            print(f"exactly {SUBJECT_COUNT} integer marks between 0 and 100.")
            return []

        if rollnum in used_roll_numbers:
            print(f"Duplicate roll number {rollnum} in students.json. No records loaded.")
            return []

        used_roll_numbers.add(rollnum)
        students.append(Student(name.strip(), rollnum, marks))

    print(f"Loaded {len(students)} student record(s).")
    return students


def get_integer(prompt, minimum=None, maximum=None):
    try:
        value = int(input(prompt).strip())
    except ValueError:
        print("Please enter a valid whole number.")
        return None

    if minimum is not None and value < minimum:
        print(f"Value must be at least {minimum}.")
        return None
    if maximum is not None and value > maximum:
        print(f"Value must not be greater than {maximum}.")
        return None
    return value


def find_student_by_roll(students, rollnum):
    for student in students:
        if student.rollnum == rollnum:
            return student
    return None


def add_student(students):
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    rollnum = get_integer("Enter roll number: ", minimum=1)
    if rollnum is None:
        return
    if find_student_by_roll(students, rollnum):
        print("That roll number already exists.")
        return

    marks = []
    for subject in range(1, SUBJECT_COUNT + 1):
        score = get_integer(f"Enter marks for subject {subject} (0-100): ", 0, 100)
        if score is None:
            print("Student was not added. Please start again.")
            return
        marks.append(score)

    students.append(Student(name, rollnum, marks))
    if save_students(students):
        print("Student added successfully.")
    else:
        students.pop()


def display_all(students):
    if not students:
        print("No student records found.")
        return
    for student in students:
        student.displaydetails()


def search_student(students):
    rollnum = get_integer("Enter roll number to search: ", minimum=1)
    if rollnum is None:
        return
    student = find_student_by_roll(students, rollnum)
    if student:
        student.displaydetails()
    else:
        print("Student not found.")


def search_by_name(students):
    query = input("Enter full or partial student name: ").strip().casefold()
    if not query:
        print("Name cannot be empty.")
        return

    matches = [student for student in students if query in student.name.casefold()]
    if not matches:
        print("Student not found.")
        return
    for student in matches:
        student.displaydetails()


def update_student(students):
    rollnum = get_integer("Enter roll number: ", minimum=1)
    if rollnum is None:
        return
    student = find_student_by_roll(students, rollnum)
    if student is None:
        print("Student not found.")
        return

    subject = get_integer(f"Enter subject number (1-{SUBJECT_COUNT}): ", 1, SUBJECT_COUNT)
    if subject is None:
        return
    score = get_integer("Enter new marks (0-100): ", 0, 100)
    if score is None:
        return

    old_score = student.marks[subject - 1]
    student.marks[subject - 1] = score
    if save_students(students):
        print("Student marks updated successfully.")
    else:
        student.marks[subject - 1] = old_score


def update_student_details(students):
    rollnum = get_integer("Enter current roll number: ", minimum=1)
    if rollnum is None:
        return
    student = find_student_by_roll(students, rollnum)
    if student is None:
        print("Student not found.")
        return

    print("\n1. Update name")
    print("2. Update roll number")
    print("3. Update both")
    choice = input("Enter your choice: ").strip()
    if choice not in {"1", "2", "3"}:
        print("Invalid choice.")
        return

    new_name = student.name
    new_rollnum = student.rollnum

    if choice in {"1", "3"}:
        new_name = input("Enter new name: ").strip()
        if not new_name:
            print("Name cannot be empty.")
            return

    if choice in {"2", "3"}:
        new_rollnum = get_integer("Enter new roll number: ", minimum=1)
        if new_rollnum is None:
            return
        existing = find_student_by_roll(students, new_rollnum)
        if existing is not None and existing is not student:
            print("That roll number already belongs to another student.")
            return

    old_name, old_rollnum = student.name, student.rollnum
    student.name, student.rollnum = new_name, new_rollnum
    if save_students(students):
        print("Student details updated successfully.")
    else:
        student.name, student.rollnum = old_name, old_rollnum


def delete_student(students):
    rollnum = get_integer("Enter roll number to delete: ", minimum=1)
    if rollnum is None:
        return
    student = find_student_by_roll(students, rollnum)
    if student is None:
        print("Student not found.")
        return

    confirm = input(f"Delete {student.name} (roll no. {rollnum})? (y/n): ").strip().lower()
    if confirm != "y":
        print("Deletion cancelled.")
        return

    index = students.index(student)
    students.pop(index)
    if save_students(students):
        print("Student deleted successfully.")
    else:
        students.insert(index, student)


def topper(students):
    if not students:
        print("No students available.")
        return
    top = max(students, key=lambda item: item.calculate_per())
    print("\nClass topper:", top.name)
    print("Roll number:", top.rollnum)
    print(f"Percentage: {top.calculate_per():.2f}%")


def sort_students(students):
    if not students:
        print("No students available.")
        return
    print("\nStudents ranked by percentage:")
    for rank, student in enumerate(
        sorted(students, key=lambda item: item.calculate_per(), reverse=True),
        start=1
    ):
        print(f"{rank}. {student.name} (Roll {student.rollnum}) - "
              f"{student.calculate_per():.2f}%")


def student_report(students):
    rollnum = get_integer("Enter roll number for report card: ", minimum=1)
    if rollnum is None:
        return
    student = find_student_by_roll(students, rollnum)
    if student is None:
        print("Student not found.")
        return
    student.generate_report()


def class_statistics(students):
    if not students:
        print("No student records available.")
        return

    percentages = [student.calculate_per() for student in students]
    highest = max(students, key=lambda item: item.calculate_per())
    lowest = min(students, key=lambda item: item.calculate_per())

    print("\n========== CLASS STATISTICS ==========")
    print("Total students:", len(students))
    print(f"Class average: {sum(percentages) / len(percentages):.2f}%")
    print(f"Highest: {highest.name} (Roll {highest.rollnum}) - "
          f"{highest.calculate_per():.2f}%")
    print(f"Lowest: {lowest.name} (Roll {lowest.rollnum}) - "
          f"{lowest.calculate_per():.2f}%")

    print("\nSubject-wise averages:")
    for subject_index in range(SUBJECT_COUNT):
        average = sum(student.marks[subject_index] for student in students) / len(students)
        print(f"Subject {subject_index + 1}: {average:.2f}")
    print("======================================")


def export_to_csv(students):
    if not students:
        print("No student records available.")
        return

    headers = (
        ["Name", "Roll Number"]
        + [f"Subject {number}" for number in range(1, SUBJECT_COUNT + 1)]
        + ["Percentage", "Overall Grade"]
    )

    try:
        with CSV_FILE.open("w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(headers)
            for student in students:
                writer.writerow(
                    [student.name, student.rollnum]
                    + student.marks
                    + [round(student.calculate_per(), 2), student.get_grade()]
                )
        print(f"Records exported successfully to {CSV_FILE.resolve()}")
    except OSError as error:
        print("Error exporting CSV:", error)


def main():
    students = load_students()

    while True:
        print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
        print("1. Add student")
        print("2. Display all students")
        print("3. Search student by roll number")
        print("4. Update student marks")
        print("5. Class topper")
        print("6. Delete student")
        print("7. Sort students by percentage")
        print("8. Reload student records")
        print("9. Print student report card")
        print("10. Search student by name")
        print("11. Update student details")
        print("12. Class statistics")
        print("13. Export student records to CSV")
        print("14. Exit")

        choice = input("Enter your choice (1-14): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_all(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            topper(students)
        elif choice == "6":
            delete_student(students)
        elif choice == "7":
            sort_students(students)
        elif choice == "8":
            students = load_students()
        elif choice == "9":
            student_report(students)
        elif choice == "10":
            search_by_name(students)
        elif choice == "11":
            update_student_details(students)
        elif choice == "12":
            class_statistics(students)
        elif choice == "13":
            export_to_csv(students)
        elif choice == "14":
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 14.")


if __name__ == "__main__":
    main()