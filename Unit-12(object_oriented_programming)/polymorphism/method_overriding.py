class Student:
    #methods
    def display(self):
        print("This is display method of Student class")

    def display1(self):
        print("This is display1 method of Student class")

    def show(self, a, b):
        print("This is show method of Student class")

    
class Test(Student):
    #method overriding
    def display(self):
        print("This is display method of Test class")
        print("I am overriding display method of Student class")

    def show(self, a, b):
        print("This is show method of Test class")
        print("Hello I am overriding show method of Student class")



#creating object of Test class
t1 = Test()
t1.display()                              #calling display method of Test class
# t1.display1()                             #calling display1 method of Student class using object of Test class
t1.show(10, 20)                          #calling show method of Test class