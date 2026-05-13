#example1:

class Addition:
    def add(self, a, b):
        return a + b

    def add(self, a, b, c):
        return a + b + c
    
    def add(self, a, b, c, d):
        return a + b + c + d
    

obj = Addition()
# print(obj.add(10, 20))  #error because of method overriding
# print(obj.add(10, 20, 30))  #error because of method overriding
# print(obj.add(10, 20, 30, 40))  #error because of method overriding






"""

NOTE:Python does not support method overloading.
    But we can achieve method overloading by using default arguments or variable length arguments.

"""






class Addition:
    def add(self, a=None, b=None, c=None, d=None):
        if a is not None and b is not None and c is not None and d is not None:
            print(a + b + c + d)
        elif a is not None and b is not None and c is not None:
            print(a + b + c)
        elif a is not None and b is not None:
            print(a + b)
        else:
            print("Invalid input")


#object of class Addition
obj = Addition()
obj.add(10, 20)              #output: 30
obj.add(10, 20, 30)          #output: 60
obj.add(10, 20, 30, 40)      #output: 100
obj.add(10)                  #output: Invalid inputs