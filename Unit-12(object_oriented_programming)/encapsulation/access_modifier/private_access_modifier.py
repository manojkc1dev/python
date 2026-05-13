#===================== Example of Private access Modifiers =========================

# class Student:
#     __college = "ABC College"        #private attributes[i.e private class attribute]

#     #constructor
#     def __init__(self, name, age):
#         self.__name = name           #private attributes[i.e. private instance attribute]
#         self.__age = age    


#     # private method
#     def __display(self):
#         print("Hello, this is private method")    #calling private attributes
#         print(f"Student name: {self.__name}")
#         print(f"Student age: {self.__age}")
#         print(f"Student college: {self.__college}")


#     #public method to access private method and private attributes
#     def display1(self):
#         print(f"Student name: {self.__name}")     #calling private attributes
#         print(f"Student age: {self.__age}")    
#         print(f"Student college: {self.__college}") 
#         self.__display()  # accessing private method inside public method which is allowed because we are accessing private method inside the class but not outside the class.


# #creating object of Student class
# s1 = Student("Deepak", 20)

# # # calling private method
# # s1.__display()  # AttributeError: because __display is private method and cannot be accessed from outside the class

# # #calling private attributes
# # print(s1.__name)               # AttributeError: because __name is private attribute
# # print(s1.__age)   
# # print(s1.__college)  


# # calling public method to access private method and private attributes
# # s1.display1()  # this will work because display1 is public method and can be accessed from outside the class and inside display1 we are accessing private method and private attributes which is allowed
# # s1._Student__display()
# # s1._Student__name
# # s1._Student__age
# # s1._Student__college


# """
# NOTE: 
#     Python data are not 100% private.
#     We can access private members(attributes and methods) of class using name mangling from outside the class.
# i.e:
# objName._ClassName__attributeName
# objName._ClassName__methodName()

# """


# #calling private method using name mangling

# s1._Student__display()  # accessed but not recommended because it breaks encapsulation principle

# s1._Student__name
# s1._Student__age
# s1._Student__college
