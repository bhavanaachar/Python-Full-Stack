
class Student:

    school = "ABC School"

    def __init__(self, name):
        self.name = name

    def display(self):
        print(self.name)

    @classmethod
    def show_school(cls):
        print(cls.school)

    @staticmethod
    def welcome():
        print("Welcome to Python")


s = Student("Rahul")

s.display()
Student.show_school()
Student.welcome()


# Output:
# Rahul
# ABC School
# Welcome to Python