# Name: Kent Winsley R. Maravilla
# Section: IV-BSIT-C
# Activity: P8 – Inheritance and Polymorphism
# Date: December 6, 2026


# Parent class containing common attributes shared by Student and Teacher.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name}. I am {self.age} years old.")


# Student inherits from Person.
class Student(Person):
    def __init__(self, name, age, course):
        super().__init__(name, age)  # Initializes inherited name and age.
        self.course = course

    def introduce(self):
        print(f"I am student {self.name}, age {self.age}, taking {self.course}.")


# Teacher also inherits from Person.
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)  # Initializes inherited name and age.
        self.subject = subject

    def introduce(self):
        print(f"I am teacher {self.name}, age {self.age}, teaching {self.subject}.")


def main():
    # Different objects are stored together to demonstrate polymorphism.
    people = [
        Student("Kent Maravilla", 24, "BSIT"),
        Teacher("Carl Ferrer", 29, "Programming"),
        Student("Tian Abalos", 23, "BSIT")
    ]

    # Calls the overridden introduce() method for each object.
    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Inheritance is shown when Student and Teacher receive name and age from Person.
# Both child classes call super().__init__() to reuse the parent's setup.
# Each child class has its own introduce() method with different information.
# Polymorphism happens when the same introduce() call works for each object in
# the people list and Python runs the version belonging to that object's class.