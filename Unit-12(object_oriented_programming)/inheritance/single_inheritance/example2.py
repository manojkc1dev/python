
class Animal:
    #constructor
    def __init__(self, name):
        self.name = name

    #method
    def eat(self):
        print("Animal is eating")
        print(f"{self.name} is eating")



class Dog(Animal):
    #method
    def bark(self):
        print(f"{self.name} is barking")


#creating object
dog = Dog("Luffy")
dog.bark()
dog.eat()