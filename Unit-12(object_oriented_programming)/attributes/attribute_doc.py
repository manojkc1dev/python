"""

#====================== Types of attributes =====================

1. Instance attributes/object attributes:
    #Attributes that are defined inside the constructor and prefixed with self keyword are known as instance attributes.
    #Instance attributes are unique for each object. We can access instance attributes using object reference variable.

2. Class attributes:
    #Attributes that are defined inside the class but outside the constructor are known as class attributes.
    #Class attributes are shared by all objects of the class. We can access class attributes using class name or object reference variable.
    

"""


#example:

class Student:                                      #properties
    institute = "Sajha InfoTech"     #class attribute
    #parameterized constructor
    def __init__(self, name, age, address):
        self.name = name                            #attribute[i.e. Instance attribute/Object attribute]
        self.age = age
        self.address = address
    
    def display(self):                              #methods
        print(f"Student name is {self.name}")
        print(f"Student age is {self.age}")
        print(f"Student address is {self.address}")
        print(f"Student institute is {self.institute}")
        # print(f"Student institute is {Student.institute}") #we can also call class attributes by class name 


#creating object 
s1 = Student("Manoj", 24, "Kathmandu")

# s1.display()                              #calling method

#or

# #calling instance(object) attributes 
# print(s1.name)
# print(s1.age)
# print(s1.address)


# #calling class attribute

# print(s1.institute)
# #or
# print(Student.institute)