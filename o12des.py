#destructor-- it is special method in python that is called when an object is a about to destroyed
#or finialized
class Employee:
    def __init__(self):
        print("construcotr ccalled")
    def __del__(self):
        print("distructor called")

E1 = Employee()
E2 = Employee()
E3 = Employee()
E4 = Employee()

del E2


