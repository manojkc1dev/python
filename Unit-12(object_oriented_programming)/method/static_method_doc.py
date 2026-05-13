"""

    3. Static Method:
        # Does not use(work with) both instance attribute and class attribute.

        # Defined by @staticmethod decorator.

        # self and cls does not used here.


"""


#example of static method:

class Student:
    #class attribute
    institution = "Sajha University"                
    #constructor                             
    def __init__(self, name, age, address):
        self.name = name                     #atributes[instance/object attributes]
        self.age = age
        self.address = address

    #static method
    @staticmethod
    def display():
        print("This is static method")
        # print(f"Student institution is {cls.institution}")       #error because static method can not access class attributes
        # print(f"Student institution is {Student.institution}")   #error because static method can not access class attributes
        # print(f"Student name is {cls.name}")                     #error because static method can not access class attributes
        # print(f"Student name is {self.name}")                    #error because static method can not access instance attributes
        # print(f"Student name is {name}")                         #error because static method can not access attributes
        # print(f"Student age is {cls.age}")                       #error because static method can not access class attributes
        # print(f"Student age is {self.age}")                      #error because static method can not access instance attributes
        # print(f"Student age is {age}")                           #error because static method can not access attributes
        # print(f"Student address is {cls.address}")               #error because static method can not access class attributes
        # print(f"Student address is {self.address}")              #error because static method can not access instance attributes
        # print(f"Student address is {address}")                   #error because static method can not access attributes


#creating object
s1 = Student("Manoj", 24, "Kathmandu")
s1.display()                              #calling static method using object name

#or

# Student.display()                         #calling static method using class name