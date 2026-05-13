class Animal:
    #constructor
    def __init__(self,name):
        self.name = name         #multiple vayesi same line ma call hunxa sub class ma 

    #method 
    def eat(self):
        print(f"{self.name} is eating")


class Dog(Animal):
    def __init__(self, name, age, color):
        self.age = age
        self.color = color
        super().__init__(name)          #self.name = name   #calling parent class constructor
        #Animal.__init__(self, name)    #self.name = name   #calling parent class constructor
        

    def display(self):
        print(f"Dog name is {self.name}")
        print(f"Dog age is {self.age}")
        print(f"Dog color is {self.color}")



#create object
dog = Dog()