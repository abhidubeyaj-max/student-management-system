from student import Student

from storage import load_students, export_to_csv

from operations import (
    add_student,
    display_all,
    search_student,
    update_student,
    delete_student,
    topper,
    sort_students,
    student_report,
    search_by_name,
    update_student_details,
    class_statistics
)


def main():

    students = load_students()

    while True:

        print("\n========== STUDENT MANAGEMENT SYSTEM ==========")

        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student by Roll Number")
        print("4. Update Student Marks")
        print("5. Class Topper")
        print("6. Delete Student")
        print("7. Sort Students by Percentage")
        print("8. Reload Student Records")
        print("9. Generate Student Report")
        print("10. Search Student by Name")
        print("11. Update Student Details")
        print("12. Calculate Class Statistics")
        print("13. Export Records to CSV")
        print("14. Exit")

        choice = input("\nEnter your choice (1-14): ").strip()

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
            print("Student records reloaded.")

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
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 14.")


if __name__ == "__main__":
    main()