"""

    Exception:
        unwanted or unexpected events that occur during the execution of a program that interrupts(disrupts) the normal flow of execution.


        

        
    #=================== How exception occurs ===============

    1. Invalid user input
    2. File not found
    3. Network issues
    4. arithmetic error(ie. cannot divide by zero)


    

    
    #=================== Exception handling ===============

    Exception handling:
        It is the process of handling(responding) to the occurrence of exceptions in a program.

    In Python, we use "try-except" block to handle the exception.

    syntax:
    try:
        #risky code that
        #i.e. here, we write code that may throw and exception
    except SomeExceptionType:
        #catch and handle the exception if it occur


"""



#====================== example of exception occurs ======================

# print("Hello")
# print(10/0)
# print("I am a programmer")





#====================== handling this exception[Exception Handling] ======================

# try:
#     print("Hello")
#     print(10/0)
#     print("I am a programmer")
# except ZeroDivisionError:
#     print("You cannot divide by Zero")      
#     print("My contact is whatsapp")

# print("My address is Kathmandu")
# print("I am learning Python")






#====================== if we don't know the type of exception occured ======================

# try:
#     print("Hello")
#     print(10/0)
#     print("I am a programmer")
# except Exception as exp:
#     print(f"your error = {exp}")     
#     print("My address is Kathmandu")

# print("I am learning Python")






#example2:

# try:
#     num = int(input("Enter a number: "))
#     print(f"You entered = {num}")
# except ValueError:
#     print("Please enter numbers only.")

# print("I am learning Pyhon-Django")



#example3:

try:
    num = int(input("Enter a number: "))
    print(f"You entered = {num}")
except Exception as exp:
    print(f"Your error = {exp}")

print("I am learning Pyhon-Django")