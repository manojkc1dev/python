#=================== class and objects ================


"""

#Q1. Create a class Student with a method that prints “I am a student”.

class Student:                            #properties
    def __init__(self, intro):
        self.intro = intro

    def student_info(self):               #methods
        print(f"I am a {self.intro}")


#creating object and calling method
info = Student("Student")
info.student_info()


#print value attributes
info = Student("I am a Student")
print(info.intro)








#Q2. Define a class Bike with attributes name and color. Create one object and print its values.

class Bike:                            #properties
    def __init__(self, name, color):
        self.name = name
        self.color = color


#creating object and calling method
bike1 = Bike("Apache", "Black")
print(f"Bike name is {bike1.name}")
print(f"Bike color is {bike1.color}")








#Q3. Create a class Mobile with model name and price. Take values using __init__ and print them.

class Mobile:          #properties
    def __init__(self, model_name, model_price):
        self.model_name = model_name
        self.model_price = model_price


#creating object and calling method
phone = Mobile("iphone 17 promax", 240000)
print(f"Mobile model name is {phone.model_name}")
print(f"Mobile model price is {phone.model_price}")








#Q4. Write a program to create a class Animal. Add a method sound() which prints “Animals make sound”.

class Animal:                            #properties
    def __init__(self, sound):
        self.sound = sound

    def animal_sound(self):               #methods
        print(f"Animals make {self.sound} sound")


#creating object and calling method
info = Animal("some")
info.animal_sound()








#Q5. Create a class Book with attributes title and author. Make an object and display the details using a method.

class Book:                            #properties
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def book_info(self):               #methods
        print(f"Book title = {self.title}")
        print(f"Book author = {self.author}")


#creating object and calling method
book1 = Book("Pride and Prejudice", "Jane Austen")
book1.book_info()






#Q6. Create a class Movie with attributes name and rating. Add method show() to print them.

class Movie:                            #properties
    def __init__(self, name, rating):
        self.name = name
        self.rating = rating

    def show(self):
        print(f"Movie name is {self.name}")
        print(f"Movie rating is {self.rating}")


#creating object and calling method
film = Movie("Dhurander", 4.25)
film.show()






#Q7. Create a class Country with attributes name and population. Add method info() to print them.

class Country:
    def __init__(self, name, population):
        self.name = name
        self.population = population

    def info(self):
        print(f"Country name is {self.name}")
        print(f"Country population is  {self.population}")


#object creating and method calling 
c1 = Country("Nepal", "3cr")
c1.info()
        







#Q8. Create a class Pen with attributes color and type. Add method describe() to print them.

class Pen:
    def __init__(self, color, type):
        self.color = color
        self.type = type

    def describe(self):
        print(f"Pen color is {self.color}")
        print(f"Pen type is {self.type}")


#object creating and method calling
pen1 = Pen("Blue", "Ballpen")
pen1.describe()









#Q10. Create a class Teacher with attributes name and subject. Add a method show_teacher().

class Teacher:
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject

    def show_teacher(self):
        print(f"Teacher name is {self.name}")
        print(f"Teacher subject is {self.subject}")


#creating object and calling method
t1 = Teacher("Mr. Deepak", "Python Programming")
t1.show_teacher()









#Q11. Create a class Laptop with attributes brand, processor, and price. Add a method specs() to print details.

class Laptop:
    def __init__(self, brand, processor, price):
        self.brand = brand
        self.processor = processor
        self.price = price

    def specs(self):
        print(f"Laptop brand is {self.brand}")
        print(f"Laptop processor is {self.processor}")
        print(f"Laptop price is {self.price}")


#creating object and calling method
l1 = Laptop("MacBook", "M1", 120000)
l1.specs()









#Q12. Create a class Bike with attributes brand and engine_cc. Add method bike_info() to display the values.

class Bike:
    def __init__(self, brand, engine_cc):
        self.brand = brand
        self.engine_cc = engine_cc

    def bike_info(self):
        print(f"Bike brand is {self.brand}")
        print(f"Bike engine capacity is {self.engine_cc} cc")

#creating object and calling method
b1 = Bike("Apache", 160)
b1.bike_info()

"""