"""

    2. Looping Statements [Iterative Statements]: for, while.
        #These statements are used to repeat a block of code multiple times based on a condition until the condition is True or False.

        
        #======================= Types of Looping Statements =======================

        a. For Loop:    [finite number of times]
            #The for loop is used to iterate over a sequence (like a list, tuple, string) or other iterable objects. It executes a block of code for each item in the sequence.
            #it runs a block of code for a specified number of times or until a certain condition is met.

                Iterable: An object capable of returning its members one at a time. Examples include lists, tuples, strings, etc.

            syntax:
            for variable in iterable:
                #body

            #or
            for variable in range(start, stop, step):
                #body

        
                


        b. while loop: 
        #while loop is used to repeat(execute) block of code until the condition is True.
        
        syntax:
        while condition:
            #body [i.e. block of code wil be executed until the condition is true]

"""



#======================= For Loop Example =======================


"""

#example 1: 
#[el is a variable that takes the value of each element in the list one by one]

for el in [1, 2, 3, "Deepak", 26, "Ktm"]:                  
    print("Hello, I am inside the for loop.")
    print("The current element is:", el)




#example 2:
for el in (1, 2, 3, "Deepak", 26, "Ktm"):
    print(el)
    print("The current element is:", el)

    


#example 3:
for c in "Manoj Khatri":
    print(c)
    print("Hello")
    print("The current character is:", c)
    
"""

"""

#================================== Examples of While Loop ===============================

"""

#example 1:

# while 20>1:
#     print("Hello, I am inside the while loop.")
#     print("20 is greater than 1.")
    


"""

#handle while loop:

i = 1
while i <=20:          #while condition is true, the block of code will be executed
    print(i)
    # i = i + 1
    i+=1


    
#or

i = 1
while True:
    print(i)
    i+=1
    if i == 21:
        break   #break statement is used to exit the loop when a certain condition is met. In this case, it will exit the loop when i becomes equal to 6.

#or

    if i > 20:
        break   #break statement is used to exit the loop when a certain condition is met. In this case, it will exit the loop when i becomes greater than 20.

                
"""




#1. WAP to generate 6 digit OTP

# import random

# otp = random.randint(111111, 999999)
# print(otp)

import random

# otp = random.randint(1,999999)
#otp = str(otp)

otp = str(random.randint(1,999999))
while len(otp) < 6:
    otp = otp+"0"

print(otp)


#or 

import secrets

otp = ''.join(secrets.choice("0123456789")for _ in range(6))

print (otp)