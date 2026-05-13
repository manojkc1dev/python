#======= Conditional statement questions =======




# #Q1. Write a program to check whether a number is greater than 50 or not.

# input_number = int(input("Enter a number: "))

# if input_number > 50:
#     print("The number is greater than 50.")
# else:
#     print("The number is not greater than 50.")

    



# #Q2. Input a number from the user. If it is divisible by 7, print "Yes", otherwise "No".

# number = int(input("Enter a number: "))

# if number % 7 == 0:
#     print("yes the number is divisible by 7.")
# else:
#     print("yes the number is not divisible by 7.")

    


   

# #Q3. Write a program to check whether a number is positive or negative.

# number = int(input("Enter a number: "))

# if number > 0:
#     print("The number is positive.")
# elif number < 0:
#     print("The number is negative.")
# else:
#     print("The number is zero.")





# #Q4. Take two numbers as input and print the largest number.

# num1 = float(input("Enter the first number: "))
# num2 = float(input("Enter the second number: "))

# if num1 > num2:
#     print("The largest number is:", num1)
# elif num2 > num1:
#     print("The largest number is:", num2)
# else:
#     print("Both numbers are equal.")





# #Q5. Input marks from the user. If marks are 40 or more, print "Pass", else print "Fail".
# #Hint:
# #marks = 50
# #but please take it from user

# input_marks = int(input("Enter your marks: "))

# if input_marks >= 40:
#     print("Congratulations! You passed.")
# else:
#     print("Sorry, you failed. Better luck next time.")


    


# #Q6. Ask the user to enter a password. If the password is "Deepak@0927", print "Access Granted",
# #else print "Access Denied".

# input_password = input("Enter your password: ")

# if input_password == "Deepak@0927":
#     print("Access Granted")
# else:
#     print("Access Denied")  


    


# #Q7. Write a program to check elif a person can get a discount.
# #Note:
# #If age is above 60, print "Senior Citizen Discount".
# #Discount and You got Rs. 500 discout", else print "No

# age = int(input("Enter your age: "))

# if age > 60:
#     print("Senior Citizen Discount")
#     print("You got Rs. 500 discount")
# else:
#     print("No Discount")


    


# #Q8. Write a program to check whether a number is divisible by 5 and 7 both. If yes, print "Hello,
# #Given Number is divisible by 5 and 7".

# input_number = int(input("Enter a number: "))

# if input_number %5 == 0 and input_number %7 == 0:
#     print("Hello, Given Number is divisible by 5 and 7")
# else:
#     print("Given Number is not divisible by 5 and 7")



    

# #Q9. Ask the user to enter "yes" or "no". If the answer is "yes", print "You agreed!", else print "You
# #disagreed."

# user_input = input("Enter 'yes' or 'no': ")

# if user_input.lower() == "yes":
#     print("You agreed!")
# elif user_input.lower() == "no":
#     print("You disagreed.")
# else:
#     print("Invalid input. Please enter 'yes' or 'no'.")


    


# #Q10. Ask the user to enter a number from 1 to 7.
# #Print the day of the week based on the number.
# #Example: 1 = sunday

# month_number = int(input("Enter a number from 1 to 7: "))

# if month_number == 1:
#     print("Sunday")
# elif month_number == 2:
#     print("Monday")
# elif month_number == 3:
#     print("Tuesday")
# elif month_number == 4:
#     print("Wednesday")
# elif month_number == 5:
#     print("Thursday")
# elif month_number == 6:
#     print("Friday")
# elif month_number == 7:
#     print("Saturday")
# else:
#     print("Invalid input. Please enter a number from 1 to 7.")





# #Q11. Ask the user to enter the number of a month (1 to 12).
# #Print the name of the month.

# month_number = int(input("Enter a number from 1 to 12: "))

# if month_number == 1:
#     print("January")
# elif month_number == 2:
#     print("February")
# elif month_number == 3:
#     print("March")
# elif month_number == 4:
#     print("April")
# elif month_number == 5:
#     print("May")
# elif month_number == 6:
#     print("June")
# elif month_number == 7:
#     print("July")
# elif month_number == 8:
#     print("August")
# elif month_number == 9:
#     print("September")
# elif month_number == 10:
#     print("October")
# elif month_number == 11:
#     print("November")
# elif month_number == 12:
#     print("December")
# else:
#     print("Invalid input. Please enter a number from 1 to 12.")



    

# #Q12. Ask the user to enter a character.
# #Check elif it is a vowel or consonant.

# character = input("Enter a character: ").lower()

# if character in ['a', 'e', 'i', 'o', 'u']:
#     print("The character is a vowel.")
# elif character.isalpha():                         #if True: [a-z or A-Z]
#     print("The character is a consonant.")
# else:
#     print("Invalid input. Please enter a single alphabet character.")

# #or

# char = input("Enter a character: ").lower()

# if char.isalpha():
#     if char == "a" or char == "e" or char == "i" or char == "o" or char == "u":
#         print("It is a vowel")
#     else:
#         print("It is a consonant")
# else:
#     print("Invalid character")


# #or

# char = input("Enter a character: ").lower()

# if char.isalpha():
#     if char in "aeiou":
#         print("It is a vowel")
#     else:
#         print("It is a consonant")
# else:
#     print("Invalid character")







# #=========== Advanced questions =======




# #Q13. Write a program to create calculator that takes two numbers and an operator (+, -, *, /) from
# #the user.

# num1 = float(input("Enter num1: "))
# operator = input("Enter operator(+ or - or / or *)")
# num2 = float(input("Enter num2: "))

# if operator == "+":
#     result = num1+num2
#     print(result)

# elif operator == "-":
#     result = num1+num2
#     print(result)

# elif operator == "/":
#     result = num1/num2
#     print(result)

# elif operator == "*":
#     result = num1*num2
#     print(result)

# else:
#     print("Invalid Operator")





# #Q14. Take two numbers as input from the user.
# #Check elif the first number is divisible by the second.
# #If yes, print "Divisible", else print "Not divisible".

# num1 = float(input("Enter num1: "))
# num2 = float(input("Enter num2: "))

# if num1 % num2 == 0:
#     print("Divisible")
# else:
#     print("Not divisible")





# #Q15. Take a number as input.
# #If the number is greater than or equal to 100, subtract 50 and print the result.
# #Else, add 20 and print the result.

# number = float(input("Enter a number: "))

# if number >= 100:
#     result = number - 50
#     print("Result after subtracting 50:", result)
# else:
#     result = number + 20
#     print("Result after adding 20:", result)





# #Q16. Write a program to find the square of a number elif it's less than 10,
# #else print the cube of the number.

# number = float(input("Enter a number: "))

# if number < 10:
#     result = number ** 2
#     print("The square of the number is:", result)
# else:
#     result = number ** 3
#     print("The cube of the number is:", result)





# #Q17. Input two numbers from the user.
# #If both numbers are equal, print "Equal numbers",
# #else print "Not equal".

# num1 = float(input("Enter num1: "))
# num2 = float(input("Enter num2: "))

# if num1 == num2:
#     print("Equal numbers")
# else:
#     print("Not equal")





# #Q18. Ask the user to enter two numbers.
# #Print the sum, only elif the sum is greater than 100.
# #Otherwise, print "Sum is too small".

# num1 = float(input("Enter num1: "))
# num2 = float(input("Enter num2: "))

# sum = num1 + num2

# if sum >100:
#     print("The sum is:", sum)
# else:
#     print("Sum is too small")





# #Q19. Take 3 subject marks from the user.
# #Find total and average.
# #If average is more than 40, print "Pass", else print "Fail".

# mark1 = float(input("Enter marks for subject 1: "))
# mark2 = float(input("Enter marks for subject 2: "))
# mark3 = float(input("Enter marks for subject 3: "))

# total = mark1 + mark2 + mark3
# average = total / 3

# if average > 40:
#     print("Pass")
# else:
#     print("Fail")








