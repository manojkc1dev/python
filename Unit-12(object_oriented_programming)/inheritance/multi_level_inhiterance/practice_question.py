#================= Multi-Level Inheritance — Questions =================

"""

#Q1.Create three classes:
# Grandparent → method: show_grandparent() prints "This is Grandparent".
# Parent inherits from Grandparent → method: show_parent() prints "This is Parent".
# Child inherits from Parent → method: show_child() prints "This is Child".
# Create an object of Child and call all three methods.

#answer:
class Grandparent:                                 #method
    def show_grandparent(self):
        print("This is Grandparent")

class Parent(Grandparent):                         #method
    def show_parent(self):
        print("This is Parent")

class Child(Parent):                               #method
    def show_child(self):
        print("This is Child")


#create an object of Child and call all three methods
child_obj = Child()
child_obj.show_grandparent()  # Output: This is Grandparent
child_obj.show_parent()       # Output: This is Parent
child_obj.show_child()        # Output: This is Child








# Q2. Create three classes with constructors:
# Country has an attribute country_name.
# State inherits from Country and adds attribute state_name.
# City inherits from State and adds attribute city_name.
# Create an object of City and print all three attributes.

#answer:
class Country:
    #constructor
    def __init__(self, country_name):
        self.country_name = country_name

class State(Country):
    #constructor
    def __init__(self, country_name, state_name):
        super().__init__(country_name)
        self.state_name = state_name

class City(State):
    #constructor
    def __init__(self, country_name, state_name, city_name):
        super().__init__(country_name, state_name)
        self.city_name = city_name
    


#method calling by using constructor
city_obj = City
city_obj = City("Nepal", "Bagmati", "Lalitpur")

print(f"Country name is {city_obj.country_name}")
print(f"State name is {city_obj.state_name}")
print(f"City name is {city_obj.city_name}")












# Q3. Create a multi-level inheritance where:
# Class A has method add(a, b) returning the sum.
# Class B inherits A and has method subtract(a, b) returning the difference.
# Class C inherits B and has method multiply(a, b) returning the product.
# Create an object of C and call all three methods.

#answer
class A:
    def add(self, a, b):
        return a + b
    
class B(A):
    def subtract(self, a, b):
        return a - b
    
class C(B):
    def multiply(self, a, b):
        return a * b
    

    
# Create an object of C and call all three methods
c_obj = C()

# Call add method from class A
sum_result = c_obj.add(10, 5)

# Call subtract method from class B
difference_result = c_obj.subtract(10, 5)

# Call multiply method from class C
product_result = c_obj.multiply(10, 5)


print(f"Sum: {sum_result}")           # Output: Sum: 15
print(f"Difference: {difference_result}")  # Output: Difference: 5
print(f"Product: {product_result}")       # Output: Product: 50












# Q4. Write a program with:
# Class Person having name and age.
# Class Employee inherits Person and adds salary.
# Class Manager inherits Employee and adds department.
# Create an object of Manager and display all details.

#answer
class Person:
    def name(self):
        print("This is the name of class Person.")

    def age(self):
        print("This is age of class Person")

class Employee(Person):
    def salary(self):
        print("This is the salary of class Employee")

class Manager(Employee):
    def department(self):
        print("This is the department of class Manager")


#calling object of Manager class
manager_obj = Manager()
manager_obj.name()        # Output: This is the name of class Person.
manager_obj.age()         # Output: This is age of class Person
manager_obj.salary()      # Output: This is the salary of class Employee
manager_obj.department()  # Output: This is the department of class Manager












#Q5. Create a multi-level inheritance where a grandchild class overrides a method from the grandparent class. In the overridden method in the grandchild class, call grandparent method.

#answer
class Grandparent:
    def show(self):
        print("This is the Grandparent class.")

class Parent(Grandparent):
    def show(self):
        print("This is the Parent class.")

class Child(Parent):
    def show(self):
        print("This is the Child class.")
        super().show()                      # Call the show method of the grandparent class


# Create an object of Child and call the show method
child_obj = Child()
child_obj.show()










# Q6. Design classes for a school system:
# School → school_name.   
# Teacher inherits School → teacher_name.
# SubjectTeacher inherits Teacher → subject_name.
# Create an object of SubjectTeacher and print all attributes.
# Note: school_name, teacher_name, subject_name are attributes.

#answer
class School:
    def __init__(self, school_name):
        self.school_name = school_name

class Teacher(School):
    def __init__(self, teacher_name, school_name):
        super().__init__(school_name)
        self.teacher_name = teacher_name

class SubjectTeacher(Teacher):
    def __init__(self, subject_name, teacher_name, school_name):
        super().__init__(teacher_name, school_name)
        self.subject_name = subject_name

# Create an object of SubjectTeacher and print all attributes
subject_teacher_obj = SubjectTeacher("Python-Django", "Deepak", "Sajha InfoTech")
print(f"School Name: {subject_teacher_obj.school_name}")  # Output: School Name: Sajha InfoTech
print(f"Teacher Name: {subject_teacher_obj.teacher_name}")  # Output: Teacher Name: Mr. Deepak
print(f"Subject Name: {subject_teacher_obj.subject_name}")  # Output: Subject Name: Python-Django









# Q7. Create three classes:
# LivingBeing → method breathe().
# Animal inherits LivingBeing → method eat().
# Dog inherits Animal → method bark().
# Create an object of Dog and call all methods.

#answer
class LivingBeing:
    def breathe(self):
        print("LivingBeing is breathing")

class Animal(LivingBeing):
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")


# Create an object of Dog and call all methods
dog_obj = Dog()
dog_obj.breathe()  # Output: LivingBeing is breathing
dog_obj.eat()      # Output: Animal is eating
dog_obj.bark()     # Output: Dog is barking











# Q8. Create a multi-level banking system:
# Bank → bank_name.
# Account inherits Bank → account_number.
# SavingsAccount inherits Account → balance.
# Create an object of SavingsAccount and print all attributes.
# Note: bank_name,account_number, balance are attributes.

#answer
class Bank:
    def __init__(self, bank_name):
        self.bank_name = bank_name

class Account(Bank):
    def __init__(self, bank_name, account_number):
        super().__init__(bank_name)
        self.account_number = account_number

class SavingsAccount(Account):
    def __init__(self, bank_name, account_number, balance):
        super().__init__(bank_name, account_number)
        self.balance = balance


# Create an object of SavingsAccount and print all attributes
savings_account_obj = SavingsAccount("Citizen Bank", "123456789", 50000)
print(f"Bank Name: {savings_account_obj.bank_name}")  # Output: Bank Name: Citizen Bank
print(f"Account Number: {savings_account_obj.account_number}")  # Output: Account Number: 123456789
print(f"Balance: {savings_account_obj.balance}")  # Output: Balance: 50000









# Q9. Write a program where:
# Vehicle class has method start().
# Car inherits Vehicle → method drive().
# ElectricCar inherits Car → method charge().
# Create an object of ElectricCar and call all three methods.

#answer
class Vehicle:
    def start(self):
        print("Vehicle is starting")

class Car(Vehicle):
    def drive(self):
        print("Car is driving")

class ElectricCar(Car):
    def charge(self):
        print("ElectricCar is charging")


# Create an object of ElectricCar and call all three methods
electric_car_obj = ElectricCar()
electric_car_obj.start()   # Output: Vehicle is starting
electric_car_obj.drive()   # Output: Car is driving
electric_car_obj.charge()  # Output: ElectricCar is charging









# Q10. Write a program:
# Device → method power_on().
# Phone inherits Device → method call().
# Smartphone inherits Phone → method browse_internet().
# Create an object of Smartphone and call all methods.

#answer
class Device:
    def power_on(self):
        print("Device is powering on")

class Phone(Device):
    def call(self):
        print("Phone is making a call")

class Smartphone(Phone):
    def browse_internet(self):
        print("Smartphone is browsing the internet")


# Create an object of Smartphone and call all methods
smartphone_obj = Smartphone()
smartphone_obj.power_on()          # Output: Device is powering on
smartphone_obj.call()              # Output: Phone is making a call
smartphone_obj.browse_internet()   # Output: Smartphone is browsing the internet









# Q11. Create classes:
# Book → title, author.
# EBook inherits Book → file size.
# PaidEBook inherits EBook → price.
# Create an object of PaidEBook and display all details.

#answer
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

class EBook(Book):
    def __init__(self, title, author, file_size):
        super().__init__(title, author)
        self.file_size = file_size

class PaidEBook(EBook):
    def __init__(self, title, author, file_size, price):
        super().__init__(title, author, file_size)
        self.price = price

        
# Create an object of PaidEBook and display all details
paid_ebook_obj = PaidEBook("Python Programming", "Manoj Khatri", 1024, 29.99)
print(f"Title: {paid_ebook_obj.title}")        # Output: Title: Python Programming
print(f"Author: {paid_ebook_obj.author}")      # Output: Author: Manoj Khatri
print(f"File Size: {paid_ebook_obj.file_size}") # Output: File Size: 1024
print(f"Price: ${paid_ebook_obj.price}")       # Output: Price: $29.99









# Q12. Make a program:
# Appliance → brand.
# WashingMachine inherits Appliance → capacity.
# AutomaticWashingMachine inherits WashingMachine → features list.
# Create an object and print details.

#answer
class Appliance:
    def __init__(self, brand):
        self.brand = brand

class WashingMachine(Appliance):
    def __init__(self, brand, capacity):
        super().__init__(brand)
        self.capacity = capacity

class AutomaticWashingMachine(WashingMachine):
    def __init__(self, brand, capacity, features):
        super().__init__(brand, capacity)
        self.features = features


# Create an object of AutomaticWashingMachine and print details
washing_machine_obj = AutomaticWashingMachine("LG", "7kg", ["Quick Wash", "Eco Mode", "Child Lock"])
print(f"Brand: {washing_machine_obj.brand}")          # Output: Brand: LG
print(f"Capacity: {washing_machine_obj.capacity}")      # Output: Capacity: 7kg
print(f"Features: {', '.join(washing_machine_obj.features)}")  # Output: Features: Quick Wash, Eco Mode, Child Lock 

"""