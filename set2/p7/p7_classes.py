# Name: Kent Winsley R. Maravilla
# Section: IV-BSIT-C
# Activity: P7 - Student Management System with Classes
# Date: December 5, 2026

# Represents a subject offered in the school.
class Subject:
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    def display_subject(self):
        print(f"{self.subject_code} - {self.subject_name}")

# Represents a student and their information.
class Student:
    def __init__(self, student_id, name, course, grade):
        self.student_id = student_id
        self.name = name
        self.course = course

        # Private attribute: accessed through methods.
        self.__grade = 0
        self.set_grade(grade)

    # Returns the student's private grade.
    def get_grade(self):
        return self.__grade

    # Changes the grade only if the value is valid.
    def set_grade(self, new_grade):
        if isinstance(new_grade, (int, float)) and 0 <= new_grade <= 100:
            self.__grade = new_grade
            return True

        print("Invalid grade! Enter a grade from 0 to 100.")
        return False

    # Updates the student's information.
    def update_information(self, new_name, new_course, new_grade):
        self.name = new_name
        self.course = new_course
        self.set_grade(new_grade)

    # Displays the student's information.
    def display_information(self):
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Course: {self.course}")
        print(f"General Average: {self.get_grade()}")
        print("------------------------------")

# Represents a section containing several students.
class Section:
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    # Adds a Student object to this section.
    def add_student(self, student):
        self.students.append(student)

    # Displays all students in the section.
    def display_students(self):
        print(f"\n===== SECTION {self.section_name} =====")

        for student in self.students:
            student.display_information()

def main():
    print("STUDENT MANAGEMENT SYSTEM")
    print("Kent Winsley R. Maravilla - IV-BSIT-C")

    # Create a subject object.
    subject = Subject("IT101", "Introduction to Computing")

    print("\n===== SUBJECT =====")
    subject.display_subject()

    # Create a section object.
    section = Section("IV-BSIT-C")

    # Create three student objects.
    student1 = Student("2026-001", "Kent Maravilla", "BSIT", 90)
    student2 = Student("2026-002", "Tian Abalos", "BSIT", 85)
    student3 = Student("2026-003", "Mark Tol", "BSIT", 92)

    # Add the students to the section.
    section.add_student(student1)
    section.add_student(student2)
    section.add_student(student3)

    # Display the original student records.
    print("\n===== ORIGINAL STUDENT RECORDS =====")
    section.display_students()

    # Update the information of the second student.
    print("\n===== UPDATING STUDENT =====")
    student2.update_information("Christian Abalos", "BSIT-C", 89)

    print("Student information updated successfully.")

    # Test invalid grade input.
    print("\n===== INVALID GRADE TEST =====")
    student3.set_grade(150)

    # Display all students after the update.
    print("\n===== UPDATED STUDENT RECORDS =====")
    section.display_students()

if __name__ == "__main__":
    main()