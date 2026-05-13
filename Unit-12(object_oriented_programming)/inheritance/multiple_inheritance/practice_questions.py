#======================= Multiple Inheritance questions ========================


"""

#Q1. Create two parent classes Parent1 and Parent2 each having a method. Create a child class that inherits from both and call the methods.

#answer:
class Parent1:
    def method1(self):
        print("Method 1 from Parent1")

class Parent2:
    def method2(self):
        print("Method 2 from Parent2")

class Child(Parent1, Parent2):
    def child_method(self):
        print("Method from Child class")


#creating object of child class
c = Child()
c.method1()  # calling method from Parent1
c.method2()  # calling method from Parent2
c.child_method()  # calling method from Child class
        











#Q2. Create two classes A and B with different methods. Create a third class C that inherits from both and call both methods.

#answer:
class A:
    def method_a(self):
        print("Method from class A")

class B:
    def method_b(self):
        print("Method from class B")

class C(A, B):
    def method_c(self):
        print("Method from class C")


#creating object of class C
c = C()
c.method_a()  # calling method from class A
c.method_b()  # calling method from class B
c.method_c()  # calling method from class C













#Q3. Create a MathOperations class with add(num1,num2) and a StringOperations class with join(s1,s2). Create a class CombinedOperations that inherits from both.

#anser:
class MathOperations:
    def add(self, num1, num2):
        return num1 + num2
    
class StringOperations:
    def join(self, s1, s2):
        return s1 + s2
    
class CombinedOperations(MathOperations, StringOperations):
    def combined_method(self):
        print("This method can use both math and string operations")


#creating object of CombinedOperations
co = CombinedOperations()

#using add method from MathOperations
result = co.add(5, 10)
print(f"Addition Result: {result}")

#using join method from StringOperations
joined_string = co.join("Hello, ", "World!")
print(f"Joined String: {joined_string}")

co.combined_method()  # calling method from CombinedOperations












#Q4. Create a class Name with a name attribute and a class Age with an age attribute. Inherit them into a Person class and in child add display() to display all details.

class Name:
    def __init__(self, name):
        self.name = name

class Age:
    def __init__(self, age):
        self.age = age

class Person(Name, Age):
    def __init__(self, name, age):
        Name.__init__(self, name)
        Age.__init__(self, age)

    def display(self):
        print(f"Person name: {self.name}")
        print(f"Person age: {self.age}")

#creating object of Person class
p = Person("Manoj", 25)
p.display()  # calling display method from Person class

"""