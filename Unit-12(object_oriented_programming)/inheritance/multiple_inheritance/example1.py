class Animal:
    def breathe(self):
        print("Breathing...")

class Mammal:
    def feed_milk(self):
        print("Feeding milk...")

class Bird(Animal, Mammal):
    def fly(self):
        print("Flying...")


#calling the parent class method using the child class object
b = Bird()
b.breathe() #calling the method of class Animal using the object of class Bird
b.feed_milk() #calling the method of class Mammal using the object of class Bird
b.fly() #calling the method of class Bird using the object of class Bird