class Animal:
    #constructor
    def __init__(self, name):
        self.name = name

    #methods
    def eat(self):
        print(f"Animal is eating")
        print(f"{self.name} is eating")


    def breathe(self):
        print("Animal is breating")


class Dog(Animal):
    #methods
    def bark(self):
        print("Dog is barking")
        print(f"{self.name} is barking")


class Puppy(Dog):
    #method
    def sleep(self):
        print("Puppy is sleeping")
        print(f"{self.name} is sleeping")

#creating object of Puppy
puppy = Puppy("Max")
# puppy.sleep()
# puppy.bark()
# puppy.eat()
# puppy.breathe()