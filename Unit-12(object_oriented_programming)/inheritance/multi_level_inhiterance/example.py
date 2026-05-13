class Animal:
    #methods 
    def eat(self):
        print(f"Animal is eating")

    def breathe(self):
        print("Animal is breathing")


class Dog(Animal):
        #methods 
        def bark(self):
            print("Dog is barking")

        def eat(self):
            print(f"Dog is eating")


class Puppy(Dog):
        #methods
        def sleep(self):
            print("Puppy is sleeping")


#calling methods 
p1 = Puppy()
p1.sleep()            #calling method
p1.bark()
p1.breathe()
p1.eat()
