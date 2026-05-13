#======{ Practice Questions (elif-elif-else)}======



""""

# Q1. Take input of three numbers: a, b, c.
# Print the greatest number among them.

input_a = float(input("Enter the first number: "))
input_b = float(input("Enter the second number: "))
input_c = float(input("Enter the third number: "))

if input_a > input_b and input_a > input_c:
    print("A is the greatest number.")

if input_b > input_a and input_b > input_c:
    print("B is the greatest number.")

if input_c > input_a and input_c > input_b:
    print("C is the greatest number.")


    



# Q2. Take time as input in 24-hour format (e.g., 13).
# If time is less than 12, print "Good Morning",
# If time is between 12 and 17, print "Good Afternoon",
# Else print "Good Evening".

input_time = int(input("Enter time in 24-hour format: "))

if input_time < 0 or input_time >= 24:
    print("Invalid input")
elif input_time >= 0 input_time < 12:
    print("Good Morning")
elif input_time >= 12 and input_time < 17:
    print("Good Afternoon")
else:
    print("Good Evening")






# Q3. Grade Calculator
# Input marks (0-100) and print grade:
# 90-100 A
# 80-89 B
# 70-79 C
# 60-69 D
# Below 60 Fail

obtained_marks = int(input("Enter a number from 0 to 100: "))

if obtained_marks < 0 or obtained_marks > 100:
    print("Invalid marks")
elif obtained_marks >= 90:
    print("Grade: A")
elif obtained_marks >= 80:
    print("Grade: B")
elif obtained_marks >= 70:
    print("Grade: C")
elif obtained_marks >= 60:
    print("Grade: D")
else:
    print("Grade: Fail")







# Q4. Odd, Even, or Zero
# Input a number.
# Print:
# “Zero”
# “Even Number”
# “Odd Number”

input_number = int(input("Enter a number: "))

if input_number == 0:
    print("Zero")
elif input_number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


    


# Q5. Student Pass/Fail with Distinction
# Input marks:
# 75 Distinction
# 40 Pass
# < 40 Fail
# Output(example):
# Enter marks : 80
# Distinction

obtained_marks = int(input("Enter a number from 0 to 100: "))

if obtained_marks < 0 or obtained marks > 100:
    print("Invalid marks")
elif obtained_marks >= 75:
    print("Distinction")
elif obtained_marks >= 40:
    print("Pass")
elif obtained_marks < 40:
    print("Fail")






# Q6. Temperature Check
# Input temperature and print:
# Temp > 30 “Hot”
# Temp 20 to 30 “Warm”
# Temp 10 to 19 “Cool”
# Below 10 “Cold”

temperature = float(input("Enter the temperature: "))

if temperature > 30:
    print("Hot")
elif temperature >= 20 and temperature <= 30:
    print("Warm")
elif temperature >= 10 and temperature <= 19:
    print("Cool")
elif temperature < 10:
    print("Cold")
else:
    print("Invalid temperature")





    
    


# Q7. Electricity Bill [Advanced question]
# Given units:
# 0-100 units Rs. 5/unit
# 101-200 units Rs. 7/unit
# Above 200 Rs. 10/unit
# Calculate total bill.

# Output(example):
# Enter units: 250
# Total Bill = 1850

bill_units = int(input("Enter units: "))

if bill_units < 0:
    print("Invalid unit")

elif bill_units <= 100:                            #0-100
    total_bill = bill_units * 5
    
elif bill_units <= 200:                                        #101-200
    total_bill = (100 * 5) + ((bill_units - 100) * 7)

else:                                                                    #above 200
    total_bill = (100 * 5) + (100 * 7) + ((bill_units - 200) * 10)

print(f"Total Bill = Rs. {total_bill}")








# Q8. Check Character Type
# Input a character and identify:
# Alphabet
# Digit
# Special Symbol

input_char = input("Enter a character: ")

if input_char.isalpha():
    print("Alphabet")
elif input_char.isdigit():
    print("Digit")
else:
    print("Special Symbol")




    



# Q9. Login System with 3 Conditions
# Input username and password:
# If username incorrect print “User not found”
# If username correct but password wrong “Incorrect password”
# If both correct “Login successful”

# Note:
# eg: for condition(testing),
# correct username = deepak26
# correct password = deepak123

#Answer:
username = input("Enter username: ")
password = input("Enter password: ")

if username != "deepak26":
    print("User not found")
elif username == "deepak26" and password != "deepak123":
    print("Incorrect password")
elif username == "deepak26" and password == "deepak123":
    print("Login successful")
else:
    print("Invalid input")








# Q10. Password Strength Checker
# Input a password:
# < 6 chars Weak
# 6-10 chars Medium
# > 10 chars Strong

password = input("Enter a password: ")

if len(password) < 6:
    print("Weak password")
elif len(password) >= 6 and len(password) <= 10:
    print("Medium password")
elif len(password) > 10:
    print("Strong password")
else:
    print("Invalid password")




    


# Q11. Parking Charge System
# Input vehicle type:
# “bike” Rs. 20/hr
# “car” Rs. 50/hr
# “bus” Rs. 100/hr

# Output(example):
# Enter vechicle type: car
# rate(or charge) = 50/hr

vehicle_type = input("Enter vehicle type (bike,car,bus): ").lower()

if vehicle_type == "bike":
    print("Rate = Rs. 20/hr")
elif vehicle_type == "car":
    print("Rate = Rs. 50/hr")
elif vehicle_type == "bus":
    print("Rate = Rs. 100/hr")
else:
    print("Invalid vehicle type")





    




# Q12. Parking Charge System [Advanced Question]
# Input vehicle type:
# “bike” Rs. 20/hr
# “car” Rs. 50/hr
# “bus” Rs. 100/hr

# Extra rule:
# If hours > 10 add Rs. 200 fine
# Calculate total bill and print.

# Output(example):
# Enter vechicle type: bike
# Enter hours parked: 12
# Total Bill = 440

#method1:
parking_vehicle_type = input("Enter vehicle type (bike,car,bus): ").lower()
parking_hours = int(input("Enter hours parked: "))

if parking_vehicle_type == "bike":
    rate = 20
elif parking_vehicle_type == "car":
    rate = 50
elif parking_vehicle_type == "bus":
    rate = 100
else:
    print("Invalid vehicle type.")
    exit()                             #exit() is used to exit(stop) the program

parking_hours_bill = parking_hours * rate

if parking_hours > 10:
    parking_hours_bill += 200

print(f"Total Bill = Rs. {parking_hours_bill}")


#or


#method1:

parking_vehicle_type = input("Enter vehicle type (bike,car,bus): ").lower()
parking_hours = int(input("Enter hours parked: "))

if parking_vehicle_type != ["car, bike, bus"]:
    print("Invalid vehicle type (name)")
    exit()                             #exit() is used to exit(stop) the program

elif parking_vehicle_type == "bike":
    rate = 20
elif parking_vehicle_type == "car":
    rate = 50
elif parking_vehicle_type == "bus":
    rate = 100
                             
parking_hours_bill = parking_hours * rate

if parking_hours > 10:
    parking_hours_bill += 200

print(f"Total Bill = Rs. {parking_hours_bill}")










# Q13. Library Fine Calculation
# Input number of overdue days:
# 0-5 Rs. 2/day
# 6-10 Rs. 5/day
# 11-30 Rs. 10/day

# Output(example):
# Enter overdue days: 8
# Fine = 40

library_fine = int(input("Enter overdue days: "))

if library_fine >= 0 and library_fine <= 5:
    fine = library_fine * 2
    print(f"Fine = Rs. {fine}")
elif library_fine > 5 and library_fine <= 10:
    fine = (5 * 2) + ((library_fine - 5) * 5)
    print(f"Fine = Rs. {fine}")
elif library_fine > 10 and library_fine <= 30:
    fine = (5 * 2) + (5 * 5) + ((library_fine - 10) * 10)
    print(f"Fine = Rs. {fine}")
else:
    print("Invalid number of overdue days")








# Q14. Library Fine Calculation
# Input number of overdue days:
# 0-5 Rs. 2/day
# 6-10 Rs. 5/day
# 11-30 Rs. 10/day

# Extra Rule:
# > 30 Rs. 500 + Membership cancel

# Output(example):
# Enter overdue days: 40
# Fine = 500
# Membership Cancel

#answer:
library_fine = int(input("Enter overdue days: "))

if library_fine >= 0 and library_fine <= 5:
    fine = library_fine * 2
    print(f"Fine = Rs. {fine}")
elif library_fine > 5 and library_fine <= 10:
    fine = library_fine * 5
    print(f"Fine = Rs. {fine}")
elif library_fine > 10 and library_fine <= 30:
    fine = library_fine * 10
    print(f"Fine = Rs. {fine}")
elif library_fine > 30:
    print("Fine = Rs. 500")
    print("Membership Cancel")
else:
    print("Invalid number of overdue days") 








# Q15. Internet Data Package Billing
# Input total data used (in GB):
# 0-5 GB Rs. 100
# 6-20 GB Rs. 300
# 21-50 GB Rs. 700

# Extra Rule:
# If data > 50 GB Rs. 1000 + Speed Reduced (Speed Cap Applied)

# Output(example):
# Enter data used: 60
# Bill = Rs. 1000
# Speed Reduced (Speed Cap Applied)

Data_used = float(input("Enter total data used (in GB): "))

if Data_used >= 0 and Data_used <= 5:
    print("Bill = Rs. 100")
elif Data_used > 5 and Data_used <= 20:
    print("Bill = Rs. 300")
elif Data_used > 20 and Data_used <= 50:
    print("Bill = Rs. 700")
elif Data_used > 50:
    print("Bill = Rs. 1000")
    print("Speed Reduced (Speed Cap Applied)")
else:
    print("Invalid data usage")

    






# Q16. Online Food Delivery Charge
# Input order amount (in Rs):
# < 500 Delivery charge Rs. 50
# 500-1000 Delivery charge Rs. 30
# > 1000 Free delivery

# Output(example):
# Enter order amount: 350
# Delivery charge = Rs. 50

order_amount = float(input("Enter order amount: "))

if order_amount < 500:
    print("Delivery charge = Rs. 50")
elif order_amount >= 500 and order_amount <= 1000:
    print("Delivery charge = Rs. 30")
elif order_amount > 1000:
    print("Free delivery")
else:
    print("Invalid order amount")

    


"""



# Q17. Online Food Delivery Charge [Advanced question]
# Input order amount (in Rs):
# < 500 Delivery charge Rs. 50
# 500-1000 Delivery charge Rs. 30
# > 1000 Free delivery

# Extra Rule:
# If order is placed after 9 PM Add Rs. 20 night-time surcharge

# Output(example):
# Enter order amount: 700
# Enter order time (24hr): 22
# Total Delivery Charge = 50


#answer:
order_amount = float(input("Enter order amount: "))
order_time = int(input("Enter order time (24hr): "))

if order_amount < 500:
    print("Delivery charge = Rs. 50")
    delivery_charge = 50
elif order_amount >= 500 and order_amount <= 1000:
    print("Delivery charge = Rs. 30")
    delivery_charge = 30
elif order_amount > 1000:
    print("Free delivery")
    delivery_charge = 0
else:
    print("Invalid order amount")
    delivery_charge = 0

if order_time >= 0 and order_time < 21:
    print(f"Total Delivery Charge = Rs. {delivery_charge}")
elif order_time >= 21 and order_time < 24:
    delivery_charge += 20
    print(f"Total Delivery Charge including night-time surcharge = Rs. {delivery_charge}")
else:
    print("Invalid order time")





"""    


# Q18. Write a program to make ATM machine.
# Hint:(given)
# balance = 80000
# pin = 5555

# Now write Atm machine program.
# Note:
# when user click on withdraw then perform withdraw logic.
# when user click on deposit then perform deposit logic.
# similary others, like real atm machine logic.

#answer:

balance = 80000
pin = 5555

print("Welcome to the ATM Machine")
input_pin = int(input("Please enter your PIN: "))

if input_pin == pin:
    print("PIN accepted. You can proceed with your transactions.")
    print("1. Withdraw")
    print("2. Deposit")
    print("3. Balance Inquiry")
    print("4. Exit")

    choose = int(input("Please select an option from (1-4): "))

    if choose == 1:
        withdraw_amount = float(input("Enter amount to withdraw: "))
        if withdraw_amount > 25000:
            print("One time withdrawal limit exceeded.")
        elif withdraw_amount > balance:
            print("Insufficient balance.")
        else:
            balance -= withdraw_amount
            print(f"Withdrawal successful. Your new balance is: Rs. {balance}")

    elif choose == 2:
        deposit_amount = float(input("Enter amount to deposit: "))
        balance += deposit_amount
        print(f"{deposit_amount} Deposit successful. Your new balance is: Rs. {balance}")

    elif choose == 3:
        print(f"Your current balance is: Rs. {balance}")

    elif choose == 4:
        print("Thank you for using our ATM Machine. Have a Great Day Sir/Madam, !!!")
    else:
        print("Invalid option selected.")
else:
    print("Incorrect PIN. Access denied.")





"""