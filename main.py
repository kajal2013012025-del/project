class Student:

    def __init__(self, roll, name, course):

        self.roll = roll
        self.name = name
        self.course = course

    def details(self):

        print(self.roll)

        print(self.name)

        print(self.course)


student = Student(1, "Kajal", "Python")

student.details()