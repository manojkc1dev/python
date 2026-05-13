from abc import ABC, abstractmethod

class Student(ABC):
    
    #abstract method[i.e. unimplemented method[body navayeko methods]]
    @abstractmethod
    def display(self):
        pass

    @abstractmethod
    def display1(self):
        pass

    #normal method[i.e. implemented method(body vayeko)]
    def show(self):
        print("Hello I am show method inside class Student")




class Test(Student):

    def display(self):
        print("Hello I am display method impleted in child class Test")
        print("k xa bro")

   
    def display1(self):
        print("Display1 method implemented in class Test")



#create object of real class(i.e. child class)
test = Test()
test.display()  #calling methods
test.display1()
test.show()