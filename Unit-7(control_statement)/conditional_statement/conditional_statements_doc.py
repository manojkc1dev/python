"""

1. Conditional Statements [Selection Statements or Decision Making Statements]:
Conditional statements allow you to execute different blocks of code based on certain conditions. The most common conditional statements in Python are if, if-else, and if-elif-else.

# These Statements are used to check conditions and execute a block of code if the condition is true.



        #========================== Types of Conditional Statements ==========================

        a. if statement: 
            # if statement is used to check conditions and execute a block of code if the condition is true. If the condition is false, the block of code is skipped.

            Syntax:
            if condition:
                #body[i.e. code will be executed if the condition is true]




        b. if-else statement: The if-else statement is used to execute one block of code if a specified condition is true, ie the if block, and another block of code if the condition is false, ie the else block. It allows you to handle both cases when a condition is true or false.

        syntax:
        if condition:
            #body[i.e. code will be executed if the condition is true]
        else:
            #body[i.e. code will be executed if the condition is false]




        c. if-elif-else statement: The if-elif-else statement is used to execute one block of code among multiple conditions. It allows you to check multiple conditions and execute the corresponding block of code for the first condition that is true.
        #if statement check first condition.
        #elif statement check next condition.
        #else statement(block) will be executed if all the conditions are false. 

        syntax:
        if condition1:
            #body[i.e. code will be executed if condition1 is true]

        elif condition2:
            #body[i.e. code will be executec if condition1 is false and condition2 is true]

        elif condition2:
            #body[i.e. code will be executec if condition1 and condition2 is false and condition3 is true]
        .
        .
        .
        .
        else:
            #body[i.e. code will be executed if all the conditions are false]


"""



#========================== Example of if Statements ==========================

"""
#example1:

if 3>2:
    prfloat("Hello, I am inside if statement")
    prfloat("3 is greater than 2.")

if 3>12:
    prfloat("Hello, I am inside if statement")
    prfloat("3 is greater than 12.")

"""



"""

#example2: WAP to take gender as input and prfloat "You are a Male." if the input is "Male" and prfloat "You are a Girl." if the input is not "Female".

gender = input("Enter your gender: ").lower()

if gender == "male":
        prfloat("You are a Male.")

if gender == "female":
        prfloat("You are a Girl.")

"""



"""
#Q3. WAP to take traffic light from user and prfloat "Stop" if the traffic light is "Red", 
# prfloat "Ready" if the traffic light is "Yellow" and prfloat "Go" if the traffic light is "Green".

traffic_light = input("Enter the traffic light color (Red, Yellow, Green): ").lower()

if traffic_light == "red":
    prfloat("Stop")

if traffic_light == "yellow":
    prfloat("Ready to Go")
    
if traffic_light == "green":
    prfloat("Go")

"""



"""

#WAP to take email and password from user input if email is deepak12@gmail.com and password is Deepak@123 then prfloat "Login successful" if email and password is incorrect then prfloat "Incorrect email or password".

email = input("Enter your email: ")
password = input("Enter your password: ")

if email == "deepak12@gmail.com" and password == "Deepak@123":
    prfloat("Login successful")

if email != "deepak12@gmail.com" and password != "Deepak@123":
    prfloat("Incorrect email or password.")

"""






#========================== Example of if-else Statements ==========================


"""

#exapmle1:

gender = input("Enter your gender: ").lower()

if gender == "male":
    prfloat("You are a boy.")
else:
    prfloat("You are a girl.")

"""



"""

#example 2: WAP to take email and password from user input if email is deepak@gmail.com and password is 1234Deepak then prfloat "Login successful" if email and password is incorrect then prfloat "Incorrect email or password".

email = input("Enter your email: ")
password = input("Enter your password: ")

if email == "deepak@gmail.com" and password == "1234Deepak":
    prfloat("Login successful")
else:
    prfloat("Incorrect email or password.")


    OR


db_email = "deepak@gmail.com"
db_password = "1234Deepak"

email = input("Enter your email: ")
password = input("Enter your password: ")

if email == db_email and password == db_password:
    prfloat("Login successful")
else:
    prfloat("Incorrect email or password.")

"""




"""

#Q3. WAP to take age as input from user if age is greater than or equal to 18 then display "You can Vote" otherwise display "You cannot vote"

age = float(input("Enter your age: "))

if age >= 18:
    prfloat("You can Vote")

else:
    prfloat("You are ineligible")

"""




"""

#Q4. WAP to make calculator 

num1 = float(input("Enter first number: "))
operator = input("Enter Operators (+ or - or / or *): ")
num2 = float(input("Enter second number: "))

if operator == "+":
    result = (num1+num2)
    print(result)

if operator == "-":
    result = (num1-num2)
    print(result)

if operator == "/":
    result = (num1/num2)
    print(result)

if operator == "*":
    result = (num1*num2)
    print(result)

"""







#=================================== Example of if-elif-else ================================


"""

#example1:

num1 = float(input("Enter num1: "))
operator = input("Enter operator(+ or - or / or *)")
num2 = float(input("Enter num2: "))

if operator == "+":
    result = num1+num2
    print(result)

elif operator == "-":
    result = num1+num2
    print(result)

elif operator == "/":
    result = num1/num2
    print(result)

elif operator == "*":
    result = num1*num2
    print(result)

else:
    print("Invalid Operator")

"""






#Q3. WAP to take traffic light from user and prfloat "Stop" if the traffic light is "Red", 
# prfloat "Ready" if the traffic light is "Yellow" and prfloat "Go" if the traffic light is "Green".

traffic_light = input("Enter the traffic lights i.e. Red, Green, Yellow: ").lower()

if traffic_light == "red":
    print("STOP")

elif traffic_light == "green":
    print("GO")

elif traffic_light == "yellow":
    print("Ready to Go")

else:
    print("Invalid traffic light")