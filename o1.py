# class student:
#     roll = 10 
#     name = "not given"
#     marks = 10.10 
#     s1 = student ()
#     print(s1.roll)
#     print(s1.name)
#     s2 = student()
#     s2.roll = 13
#     print(s2.roll)
#     print(s2.name)
class Student:
    # Class variables
    roll = 10
    name = "not given"
    marks = 100

    # Parameterized constructor
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks

    def display(self):
        print(self.roll)
        print(self.name)
        print(self.marks)


s1 = Student(14, "Arjun", 15)
s2 = Student(15, "Akansha", 10.19)

s1.display()
s2.display()
