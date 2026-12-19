#abstraction - is python is a major piller of object oriented progrmming 
#concepts that hides the complex internal implementation details and exposes only the essential features to the user 
 #how it work in python
#ek aesi class jiska obect nhi bnta h
#abstract mrthod : methods declared insisde an abstract class wtihout any impleemnetation any child class that 
# inherits from the abstract class mustprovide its own implemnetation for these methods  or pyhton will raise a type error 
from abc import ABC #abc = abstract base class
class Rectangle(ABC):
    @abstractmethod 
    def area(self,l,b):
          return l*b
class Abs_cls(Rectangle):
     def area(self, l ,b):
          return super().area(l,b)
R = Abs_cls()
print(R.area(10,20))
