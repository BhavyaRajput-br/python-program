class employee:
    def _init_(self):
        print("Address of self:",id(self))
        print("hello")
        self.name=input("enter value")
    obj1 = Employee()
    print("Address of object 1:", id(obj1))

    obj2 = Employee()
    print("Address of object 2:", id(obj2)) 
    print(obj1.name)
    print(obj2.name)
    
    a.defaultconstructor
    b.parameterizedconstructor
    c.copyconstructor

