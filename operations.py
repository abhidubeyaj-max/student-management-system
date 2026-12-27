
from student import Student
from storage import save_students

SUBJECT_COUNT = 5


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

    rollnum = get_integer("Enter roll number: ", 1)

    if rollnum is None:
        return

    if find_student_by_roll(students, rollnum):
        print("Roll number already exists.")
        return

    marks = []

    for subject in range(1, SUBJECT_COUNT + 1):
        score = get_integer(
            f"Enter marks for subject {subject} (0-100): ", 0, 100
        )

        if score is None:
            print("Student was not added.")
            return

        marks.append(score)

    student = Student(name, rollnum, marks)
    students.append(student)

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
    rollnum = get_integer("Enter roll number to search: ", 1)

    if rollnum is None:
        return

    student = find_student_by_roll(students, rollnum)

    if student:
        student.displaydetails()
    else:
        print("Student not found.")


def search_by_name(students):
    query = input("Enter student name: ").strip().casefold()

    if not query:
        print("Name cannot be empty.")
        return

    matches = [
        student for student in students
        if query in student.name.casefold()
    ]

    if not matches:
        print("Student not found.")
        return

    for student in matches:
        student.displaydetails()


def update_student(students):
    rollnum = get_integer("Enter roll number: ", 1)

    if rollnum is None:
        return

    student = find_student_by_roll(students, rollnum)

    if student is None:
        print("Student not found.")
        return

    subject = get_integer(
        f"Enter subject number (1-{SUBJECT_COUNT}): ",
        1, SUBJECT_COUNT
    )

    if subject is None:
        return

    score = get_integer("Enter new marks (0-100): ", 0, 100)

    if score is None:
        return

    old_score = student.marks[subject - 1]
    student.marks[subject - 1] = score

    if save_students(students):
        print("Marks updated successfully.")
    else:
        student.marks[subject - 1] = old_score


def delete_student(students):
    rollnum = get_integer("Enter roll number to delete: ", 1)

    if rollnum is None:
        return

    student = find_student_by_roll(students, rollnum)

    if student is None:
        print("Student not found.")
        return

    confirm = input(
        f"Delete {student.name}? (y/n): "
    ).strip().lower()

    if confirm != "y":
        print("Deletion cancelled.")
        return

    index = students.index(student)
    students.pop(index)

    if save_students(students):
        print("Student deleted successfully.")
    else:
        students.insert(index, student)


def update_student_details(students):
    rollnum = get_integer("Enter current roll number: ", 1)

    if rollnum is None:
        return

    student = find_student_by_roll(students, rollnum)

    if student is None:
        print("Student not found.")
        return

    print("1. Update name")
    print("2. Update roll number")
    print("3. Update both")

    choice = input("Enter choice: ").strip()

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
        new_rollnum = get_integer("Enter new roll number: ", 1)

        if new_rollnum is None:
            return

        existing = find_student_by_roll(students, new_rollnum)

        if existing is not None and existing is not student:
            print("Roll number already exists.")
            return

    old_name = student.name
    old_rollnum = student.rollnum

    student.name = new_name
    student.rollnum = new_rollnum

    if save_students(students):
        print("Student details updated.")
    else:
        student.name = old_name
        student.rollnum = old_rollnum


def topper(students):
    if not students:
        print("No students available.")
        return

    top = max(students, key=lambda s: s.calculate_per())

    print("Class topper:", top.name)
    print("Roll number:", top.rollnum)
    print(f"Percentage: {top.calculate_per():.2f}%")


def sort_students(students):
    if not students:
        print("No students available.")
        return

    ranked = sorted(
        students,
        key=lambda s: s.calculate_per(),
        reverse=True
    )

    for rank, student in enumerate(ranked, start=1):
        print(
            f"{rank}. {student.name} - "
            f"{student.calculate_per():.2f}%"
        )


def student_report(students):
    rollnum = get_integer("Enter roll number: ", 1)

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

    percentages = [s.calculate_per() for s in students]

    highest = max(students, key=lambda s: s.calculate_per())
    lowest = min(students, key=lambda s: s.calculate_per())

    print("\n========== CLASS STATISTICS ==========")
    print("Total students:", len(students))
    print(f"Class average: {sum(percentages) / len(percentages):.2f}%")

    print(
        f"Highest: {highest.name} - "
        f"{highest.calculate_per():.2f}%"
    )

    print(
        f"Lowest: {lowest.name} - "
        f"{lowest.calculate_per():.2f}%"
    )

    print("\nSubject-wise averages:")

    for i in range(SUBJECT_COUNT):
        average = sum(s.marks[i] for s in students) / len(students)
        print(f"Subject {i + 1}: {average:.2f}")