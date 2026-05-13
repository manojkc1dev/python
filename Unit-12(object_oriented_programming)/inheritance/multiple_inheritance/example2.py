class Animal:
    #constructor
    def __init__(self, name):
        self.name = name

    #methods
    def breathe(self):
        print("Breathing...")
        print(f"{self.name} is breathing...")

class Mammal:
    #methods
    def feed_milk(self):
        print("Feeding milk...")
        print(f"{self.name} is feeding milk...")

class Bird(Animal, Mammal):
    #methods
    def fly(self):
        print("Flying...")
        print(f"{self.name} is flying...")


#calling the parent class method using the child class object
b = Bird("Sparrow")
b.breathe() #calling the method of class Animal using the object of class Bird
b.feed_milk() #calling the method of class Mammal using the object of class Bird
b.fly() #calling the method of class Bird using the object of class Bird