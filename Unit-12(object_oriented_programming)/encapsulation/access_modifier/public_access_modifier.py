#===================== Example of Public access Modifiers =========================

# class Student:
#     college = "ABC College"        # class attribute [i.e. public class attribute]

#     def __init__(self, name, age):
#         self.name = name           # instance attribute[i.e. public class attributes]
#         self.age = age    


#     # public method[i.e. public instance method]
#     def display(self):
#         print(f"Student name: {self.name}")
#         print(f"Student age: {self.age}")
#         print(f"Student college: {Student.college}")



# #creating object of Student class
# student1 = Student("Deepak", 20)

# #calling (accessing) public methods
# student1.display()

# #calling (accessing) public attributes
# print(student1.name)
# print(student1.age)
# print(student1.college)
# print(Student.college)