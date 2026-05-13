#===================== Example of Protected access Modifiers =========================

class Student:
    _college = "ABC College"        #protected attributes[i.e protected class attribute]

    #constructor
    def __init__(self, name, age):
        self._name = name           #protected attributes[i.e. protected instance attribute]
        self._age = age   

    
    # protected method
    def _display(self):
        print("Hello, this is protected method")    #calling protected attributes
        print(f"Student name: {self._name}")
        print(f"Student age: {self._age}")
        print(f"Student college: {self._college}")

    
    def display1(self):
        print(f"Student name: {self._name}")     #calling protected attributes
        print(f"Student age: {self._age}")    
        print(f"Student college: {self._college}")
        self._display()                              #accessing protected method




class Test(Student):
    def test_method(self):
        print(f"Student name: {self._name}")     #calling protected attributes
        print(f"Student age: {self._age}")    
        print(f"Student college: {self._college}")
        self._display()                              #accessing protected method



#creating object of Student class
t = Test("Deepak", 20)
t.display1()                 #accessed ==> but we do not access according to python rules.
print(t._name)       
print(t._age)
print(t._college)
t._display()                #accessed ==> but we do not access according to python rules.       