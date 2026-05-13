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

    def __init__(self, name, age, breed):
        super().__init__(name)                              #self.name = name
        # Animal.__init__(self, name)
        self.age = age
        self.breed = breed

    #methods
    def bark(self):
        print("Dog is barking")
        print(f"{self.name} is barking")
    
    def display(self):
        print(f"Dog name = {self.name}")
        print(f"Dog Age = {self.age}")
        print(f"Dog Breed = {self.breed}")


class Puppy(Dog):
    #method
    def sleep(self):
        print("Puppy is sleeping")
        print(f"{self.name} is sleeping")

#creating object of Puppy
puppy = Puppy("Max", 2, "White")
puppy.sleep()
puppy.bark()
puppy.eat()
puppy.breathe()
puppy.display()