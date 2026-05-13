class Animal:
    #methods
    def eat(self):
        print("Animal is eating")

    def breathe(self):
        print("Animal is breathing")
        # self.eat()

class Dog(Animal):
    def bark(self):
        print("Dog is barking-bhowbhowbhow")
        # self.eat()                                  #calling child class method 
        # super().eat()
        # Animal.eat(self)

    def eat(self):
        print("Hello I am eating method inside class dog")


#creating object of child(Dog) class
d1 = Dog()
d1.bark()         #accessing bark method of child class using child class object
# d1.breathe()     #accessing breathe method of parent class using child class object
# d1.eat()        #accessing eat method of parent class using child class object



