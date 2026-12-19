#STATICMETHOD CLASS METHOD
# a static method does not receive self or class as its first argumnet 
# it cannot directly access the instance vaiable 
#it can not directly access the class vairable 
#it behaves like a regular function which is places inside the class

class calculator:
    def _init_(self,x,y):
        self.x = x
        self.y = y 
    @staticmethod 
    def add(x,y):
        return x+y
c1 = calculator(10,20)
print(c1.add(10,20))