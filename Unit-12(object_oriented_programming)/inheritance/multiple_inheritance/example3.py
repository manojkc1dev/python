class Animal:
    #constructor
    def __init__(self, name):
        self.name = name

    #methods
    def breathe(self):
        # print("Breathing...")
        print(f"{self.name} is breathing...")

class Mammal:
    #constructor
    def __init__(self, age, color):
        self.age = age
        self.color = color

    #methods
    def feed_milk(self):
        # print("Feeding milk...")
        print(f"{self.name} is feeding milk...")

    def display(self):
        print(f"Age: {self.age}")
        print(f"Color: {self.color}")

class Bird(Animal, Mammal):
    #constructor
    def __init__(self, name, age, color, breed, price):
        Animal.__init__(self, name) #calling the constructor of class Animal
        Mammal.__init__(self, age, color) #calling the constructor of class Mammal
        self.breed = breed
        self.price = price

    #methods
    def fly(self):
        print("Flying...")
        print(f"{self.name} is flying...")

    def display1(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Color: {self.color}")
        print(f"Breed: {self.breed}")
        print(f"Price: {self.price}")


#calling the parent class method using the child class object
b = Bird("Sparrow", 2, "Brown", "House Sparrow", 50)
# b.breathe() #calling the method of class Animal using the object of class Bird
# b.feed_milk() #calling the method of class Mammal using the object of class Bird
# b.fly() #calling the method of class Bird using the object of class Bird
# b.display() #calling the method of class Bird using the object of class Bird
b.display1() #calling the method of class Bird using the object of class Bird