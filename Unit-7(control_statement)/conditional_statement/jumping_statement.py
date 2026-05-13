"""

    1. Jumping Statement[or Access Control Modifiers]: break, continue, pass
        #Jumping statement is used to control the flow of the loop. It is used to jump to a specific part of the loop or to exit the loop.

        #============= Types of Jumping Statement =============

        1. break: It is used to exit the loop when a certain condition is met. It can be used in both "for" and "while" loops.

        2. continue: It is used to skip the current iteration(step/round) of the loop and move to the next iteration. It can be used in both "for" and "while" loops.

        3. pass: It is used as a placeholder for future code. It is used when the code is not yet implemented or when the code is intentionally left blank. It can be used in both "for" and "while" loops. 
        #we can pass in any block of code, it will not do anything, it will just pass the control to the next statement. eg.(if statement, for loop, while loop, function, class, method etc.)

"""
    
#================== Examples of Break Statement ===============================

#example 1:
# for i in [1,2,34,5,6,7,8,9,10]:
#     print(i)
#     break

#example 2:
# for i in [1,2,3,4,5,6,7,8,9,10]:
#     print(i)                  
#     if i == 5:                     #it works as serial wise, it will print the number and then check
#                                    #the condition, if the condition is true, it will break the loop.
#         break
#     print("Hello")


#================== Examples of Continue Statement ===============================

#example 1:
# for i in [1,2,3,4,5,6,7,8,9,10]:
#     print(i)                                      
#     continue
#     print("Hello")                    #it will skip the print statement and move to the next iteration of 
                                      #the loop.                     



#example 2:
# for i in [1,2,3,4,5,6,7,8,9,10]:
#     print(i)                  
#     if i == 5:         #it skips the current iteration when i is equal to 5 and move to the next iteration.
#         continue
#     print("Hello")




#================== Examples of Pass Statement ===============================


#example 1:
if 30>20:
    pass    #it does nothing, it just passes the control to the next statement. It is used as a placeholder for future code.

#example 2:
for i in range(1,11):
    pass    #it does nothing, it just passes the control to the next statement. It is used as a placeholder for future code.