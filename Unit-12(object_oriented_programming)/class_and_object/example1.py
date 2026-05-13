"""
    Self:
        Self is a reference parameter that refers to the current objects.

        #it is used to accell(all) properties(attributes) and methods inside the class only.


"""


#example1:

# class Student:
#     #methods(function)
#     def show(self):
#         print("I am a show method inside class student")
#         print("Hello")


#     def display(self):
#         print("I am display method")
#         print("k xa brother")
    



#create object of class Student

# s1 = Student()

# s1.show()                 #calling method(function)
# s1.display()

#or


# s1 = Student()
# s2 = Student()

# s1.show()             #calling methods
# s2.display()          #calling methods






#======================= Use of Self ========================

# class Student:
#     #methods(function)
#     def show(self):
#         print("I am a show method inside class student")
#         print("Hello")


#     def display(self):
#         print("I am display method")
#         print("k xa brother")
#         self.show()
    

# #creating object
# s1 = Student()

# # s1.show()

# s1.display()









#example2:
#class Human:
    #method eat, breath, speak

    #note:
    #create 3 objects of class Human and call all the methods using those objects.


class Human:
    def eat(self):
        print("I am eat method of Human class.")
        print("We shouldn't eat junk food.")

    def breath(self):
        print("I am breath method of Human class.")
        print("We should breath in fresh air.")

    def speak(self):
        print("I am Speak method of Human class.")
        print("We should Speak Politely.")
        self.eat()
        self.breath()




# h1 = Human()

# h1.eat()
# h1.breath()
# h1.speak()

#or

# h1.speak()



#or


# h1 = Human()
# h2 = Human()
h3 = Human()

# h1.eat()
# h2.breath()
h3.speak()