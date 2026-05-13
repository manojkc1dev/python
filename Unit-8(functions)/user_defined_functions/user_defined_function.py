""" 
    2. User Defined Function:
       # The functions that are defined by the user(programmer) is known as user defined function.

       # we use "def" keyword infront of function name to define user defined function.

        syntax
        #Function Defintion
        def functionName():
            #body

        
        #function calling
        functionName()

        

        # we can pass any number of parameters(arguments) into the function.

        syntax
        #Function Defintion
        def functionName(param1, param2, ....., paramN):
            #body

        
        #function calling
        functionName(arg1, arg2,....., argN)
        


"""

#example1
# #Function
# def manoj():
#     print("Welcome to python online class at 8 am")
#     print("Hello Hello k xa")


# #function call
# manoj()



# #example2:
#Function Definition
# def display():
#     print("hello I am display method")
#     print("I always display information of user")
#     print("dkkdkdkdkdk")



# #funtion calling
# display()





"""""
function with parameters example

"""

# #Function Definition
# def area_rectangle(l, b):       #eg: l=2, b=3                      #l, b ==> parameters
#     area = l*b      #area = 2*3
#     print(f"Area of Rectangle = {area}")



# #function calling
# area_rectangle(2, 3)        #2, 3 ==> arguments


#or dynamic
length = float(input("Enter length of rectangle: "))        #eg: 5
breadth = float(input("Enter breadth of rectangle: "))      #eg: 10

#Function Definition
def area_rectangle(l, b):       #eg: l=2, b=3                      #l, b ==> parameters
    area = l*b      #area = 2*3
    print(f"Area of Rectangle = {area}")



#function calling
# area_rectangle(2, 3)        #2, 3 ==> arguments
area_rectangle(length, breadth)        #2, 3 ==> arguments



""" 
    WAP to add three numbers using function.

"""
# #function Definition
# def addThreeNumbers(num1, num2, num3):  #num1=5, num2=10, num3=15     #num1, num2, num3 ===> parameters
#     total = num1+num2+num3
#     print(f"Addition of 3 numbers = {total}")



# #Function calling
# addThreeNumbers(5, 10, 15)


""" 
WAP to print your 5 friends name using function.


"""

# #function definition
# def showFriends():
#     print("My first friend name = Manoj")
#     print("My first friend name = Sujal")
#     print("My first friend name = Pradeep")
#     print("My first friend name = Arjun")
#     print("My first friend name = Ashish")


# #function calling
# showFriends()



#or
# #function definition
# def showFriends(friend1, friend2, friend3, friend4, friend5):
#     print(f"My first friend name = {friend1}")
#     print(f"My first friend name = {friend2}")
#     print(f"My first friend name = {friend3}")
#     print(f"My first friend name = {friend4}")
#     print(f"My first friend name = {friend5}")


# #function calling
# showFriends("Manoj", "Sujal", "Pradeep", "Arjun", "Ashish")



