"""

    Parameterized Constructor:
        #Constructor that have parameters is known as parameterized constructor.
        #We can pass different values to the parameters of constructor at the time of creating object.


        syntax:
        def __init__(self, parameter1, parameter2,.....parameter n)
            pass


"""


#example:

class Student:                            #properties
    #parameterized constructor
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address
    
#     def display(self):                       #methods
#         print(f"Student name is {self.name}")
#         print(f"Student age is {self.age}")
#         print(f"Student address is {self.address}")


# #creating object 
# s1 = Student("Manoj", 24, "Kathmandu")
# s1.display()                                   # calling method


#calling attributes
s1 = Student("Manoj khatri", 24, "Kathmandu")
print(s1.name)
print(s1.age)
print(s1.address)


