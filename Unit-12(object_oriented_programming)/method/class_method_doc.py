"""  
        Class Method:
            # Works with class attributes(varibles) only.
            [i.e. Can acess class attributes only.]

            # Defined with using @classmethod and cls.
                i.e. # Defined by using @classmethod decorator
                     # 1st parameter is cls.

            # class method called(accessed) by using both object name & class name.
            i.e. 
            objName.method()
                or
            ClassName.method()
            


"""






#example of class method:

class Student:
    #class attribute
    institution = "Sajha University"                
    #constructor                             
    def __init__(self, name, age, address):
        self.name = name                     #atributes[instance/object attributes]
        self.age = age
        self.address = address

    #class method
    @classmethod
    def display(cls):
        print(f"Student institution is {cls.institution}")
        print(f"Student institution is {Student.institution}")
        # print(f"Student name is {cls.name}")                     #error because class method can access class attributes only
        # print(f"Student age is {cls.age}")                       #error because class method can access class attributes only
        # print(f"Student address is {cls.address}")               #error because class method can access class attributes only
       

#creating object
s1 = Student("Manoj", 24, "Kathmandu")
# s1.display()                              #calling class method using object name

#or

# Student.display()                         #calling class method using class name