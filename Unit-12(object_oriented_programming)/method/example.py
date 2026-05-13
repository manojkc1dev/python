#============== methods and tpyes questions =========

"""

# Q1. Create a class Person with instance method greet() that prints a hello message.

class Person:
    def __init__(self, greeting):
        self.greeting = greeting

    def greet(self):
        print(self.greeting)


#creating object
p1 = Person("Hello, welcome to Python programming!")
p1.greet()                                                   # calling instance method








# Q2. Use a static method to check whether a number is even or odd.

class NumberCheck:
    def __init__(self, num):
        self.num = num

    @staticmethod
    def is_even(num):
        if num % 2 == 0:
            return "Even"
        else:
            return "Odd"

#creating object
n1 = NumberCheck(10)
print(NumberCheck.is_even(n1.num))                           


"""










# #======= constructor and its types =====


"""

# Q1. Create a class called Student with a constructor that initializes name and age.
# Then create an object and print the values.

#answer
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

#creating object
s1 = Student("Manoj", 20)
print(f"Student Name is {s1.name}") 
print(f"Student age is {s1.age}")











# Q2. Create a class Car with a constructor that initializes brand and model.
# Add a method to display the car details.

#answer
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_details(self):
        print(f"Car Brand: {self.brand}, Model: {self.model}")


#creating object
c1 = Car("Toyota", "Hilux")
c1.display_details()











# Q3. Create a class Animal with a constructor that prints "Animal Created" when object is made.

#answer
class Animal:
    def __init__(self):
        print("Animal Created")

#creating object
a1 = Animal()












#  Q4. Create a class Rectangle with a constructor that accepts length and width.
#  Add a method to calculate and return area.

#answer
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width
    

#creating object
r1 = Rectangle(5, 3)
print(f"Area of Rectangle is: {r1.area()}")















# Q5. Create a class Employee that has a constructor to initialize name and salary.
# Print the data using a method.

#answer
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print(f"Employee Name: {self.name}, Salary: {self.salary}")


#creating object
e1 = Employee("Manoj", 50000)
e1.display_info()












# Q6. Create a class Person with default constructor (no parameters).
# When an object is created, it should print "Person object created".

#answer
class Person:
    def __init__(self):
        print("Person object created")

#creating object
p1 = Person()













# Q7. Create a class Vehicle. Constructor should accept brand, type, and speed.
# Add method is_fast() that returns True if speed > 100.

#answer
class Vehicle:
    def __init__(self, brand, type, speed):
        self.brand = brand
        self.type = type
        self.speed = speed

    def is_fast(self):
        return self.speed > 100
    

#creating object
v1 = Vehicle("Mustang", "Sports Car", 150)
print(f"Is the vehicle fast? {v1.is_fast()}")



"""