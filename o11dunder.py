
#dunder method  : in python are special method whose names start and end with double undercore(__)
#they are also called magic methods or spaecial methods 
#python uses these methods to define hoe tht objects behaves with built in operations such as printing addition subtraction comparison object creations etc..

 #common dunder methods 
 #1. __init__: initialize and object 
 #2. __str__() : return a user friendly string 
#3. __repr__() : defoned behaviour of len()
##4. __add__() : defines  behaviour of +
#5. __add__() : define behaviour of ==
#7. _del_() : called ehen an object is finailised...
class employee:
    def __init__(self,name):
        self,name = name
    def __str__(self):
        return f"employee name is :{self,name}"
    s1= employee('akash')
    print(s1)