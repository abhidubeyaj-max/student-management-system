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



