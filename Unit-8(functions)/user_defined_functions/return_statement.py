"""

    Return Statement:
    The return statement is used to exit a function and optionally pass back a value to the caller. It is a fundamental part of function definitions and allows functions to produce output that can be used elsewhere in the program.


    #========= Rules for using return statement ===========

    1. A return statement can be used to return a value from a function. The value can be of any data type, such as a number, string, list, or even another function.

    2. A return statement can be used to exit a function early. When a return statement is executed, the function terminates immediately, and any code after the return statement will not be executed.

    3. A function can have multiple return statements, but only one of them will be executed during a single function call. The return statement that is executed will determine the value that is returned to the caller.


"""

#Function Definitions
def area_of_rectangle(l, b):
    area = l * b
    return area

#Function Calling
print(area_of_rectangle(5, 3))   #Output: 15

#or

result = area_of_rectangle(5, 3)
print(result)   #Output: 15