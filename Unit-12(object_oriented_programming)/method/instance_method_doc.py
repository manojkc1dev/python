"""

    1. instance method[normal method/object method/non-static method]:

        # Works with  instance(object) attributes and class attribute.
        [i.e. Can access(use) both instance (object) attributes and class attributes.]
            
        

        # Defined with self paramter.
        [i.e 1st parameter is self]  

        #instance method called(accessed) using object name only.  

"""


#example of instance method:

class Student:
    #class attribute
    institution = "Sajha University"                 
    #constructor                             
    def __init__(self, name, age, address):
        self.name = name                     #atributes[instance/object attributes]
        self.age = age
        self.address = address

    #method[i.e, instance method]
    def display(self):
        print(f"Name: {self.name}")
        print(f"age: {self.age}")
        print(f"Address: {self.address}")
        print(f"Institution: {self.institution}")
        # print(f"Institution: {Student.institution}")  #accessing class attribute using class name


#creating object of Student class
s1 = Student("Manoj", 24, "Kathmandu")
s1.display()                              #calling instance method using object name