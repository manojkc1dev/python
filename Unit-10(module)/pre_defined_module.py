"""

    1. Pre-defined module / In-built module:
        A module that is already present in Python is called built-in module. We can use built-in module by importing it in our code. 
        eg:  random etc.


"""

#========================== using "import" statement ==========================

# #example1:

# import 

# print(sqrt(16))      #4.0
# print(pow(2, 3))     #8.0
# print(floor(7/3))    #2
# print(ceil(8/3))     #3





#========================== using "from" statement ==========================

#example1:

# from math import ceil, floor, sqrt, pow
# # from import pow

# print(sqrt(16))      #4.0
# print(pow(2, 3))     #8.0
# print(floor(7/3))    #2
# print(ceil(8/3))     #3




#example2:

#using "import" statement
import random

# print(random.randint(10000, 99999))
# otp = random.randint(10000, 99999)

# print(otp)

machine_answer = random.choice(["rock", "paper", "scissor"])
print(machine_answer)