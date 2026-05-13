#example1:

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1/num2
    print(f"Your answer = {result}")

except ValueError:
    print("Please enter numbers only")

except ZeroDivisionError:
    print("You cannot divide by zero.")
    print("num2 cannot be zero")

except Exception as exp:
    print(f"Your error = {exp}")
