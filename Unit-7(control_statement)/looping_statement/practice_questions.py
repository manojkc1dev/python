"""

#Q1. WAP to display each element of following list using for loop:
myList = [1,2,3,4,5,6,7,8,9,10]

for el in myList:
    print(el)
    

    


#Q2. WAP to display even number of following list using for loop:
myList = [1,2,3,4,5,6,7,8,9,10]

for el in myList:
    if el %2 == 0:
        print(el)

        



#Q3. WAP to display even number of following list using for loop:
myList = [1,2,3,4,5,6,7,8,9,10]

for el in myList:
    if el %2 == 1:
        print(el)

        



#Q4. WAP to display even and odd of following list using for loop:
myList = [1,2,3,4,5,6,7,8,9,10]

for el in myList:
    if el %2 ==0:
        print(el)

print()

for el in myList:
    if el %2 !=0:
        print(el)





#5. WAP to display even number of following list using for loop:
myList = [1,2,3,4,5,6,7,8,9,10]             #Output:[2,4,6,8,10]

evenList = []

for el in myList:
    if el %2 ==0:
        evenList.append(el)

print(evenList)




#6. WAP to display odd number of following list using for loop:
myList = [1,2,3,4,5,6,7,8,9,10]          #oddList:[1,3,5,7,9]

oddList = []

for el in myList:
    if el%2 !=0:
        oddList.append(el)
print(oddList)





#7. WAP to display even and odd number of following list using for loop:
myList = [1,2,3,4,5,6,7,8,9,10]  
#Output:     
#evenList:[2,4,6,8,10] 
#oddList:[1,3,5,7,9]

evenList = []
oddList = []

for el in myList:
    if el%2 ==0: 
        evenList.append(el)
    else:
        oddList.append(el)

# print(oddList)
# print(evenList)

#or

# print(f"EvenList = {evenList}")
# print(f"OddList = {oddList}")

"""



#Q8.WAP to display even and odd number of following list using for loop:

List = [1,2,3,4,5,6,7,8,9,10]  
#Output:     
#evenList:5
#oddList:5

# evenList = []
# oddList = []

# for el in List:
#     if el%2 == 0:
#         evenList.append(el)
#     else:
#         oddList.append(el)

# print(f"EvenList = {len(evenList)}")
# print(f"OddList = {len(oddList)}")

#or

# evencount = 0
# oddcount = 0

# for el in List:
#     if el%2 == 0:
#         evencount=evencount+1
#     else:
#         oddcount=oddcount+1

# print(f"EvenList = {evencount}")
# print(f"OddList = {oddcount}")



"""

======================================================================================================

range:
    syntax:
    range(start, end, step)

    NOTE:
        end value is not included

    #example
   range(1, 100)    #1,2,3,...,99



======================================================================================================

"""

#print numbers from 1 to 100

# for i in range(1,101,1):
#     print(i)



#WAP to print even number from 1 to 100

# for i in range(1, 101,1):
#     if i %2 ==0:
#         print(i)

#or

# for i in range(2,101,2):
#     print(i)



#WAP to print odd number from 1 to 100

# for i in range(1, 101, 1):
#     if i %2 !=0:
#         print(i)

#or

# for i in range(1,101,2):
#     print(i)