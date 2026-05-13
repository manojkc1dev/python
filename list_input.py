# take friends name as input list
#in two line
# friends = input("Enter friends name seperated by space: ")

# result = friends.split()    #remove all white space, tab space, line spaces

# print(result)
# print(type(result))



#========= in one line =============

# friends = input("Enter friends name seperated by space: ").split()


# print(friends)
# print(type(friends))


# # take input as tuple
# friends = tuple(input("Enter friends name seperated by space: ").split()) 
# print(friends)
# print(type(friends))

# # take input as set
# friends = set(input("Enter friends name seperated by space: ").split()) 
# print(friends)
# print(type(friends))





# #============ Take integer numbers list  as input from user ===========

# numbers = input("Enter numbers  seperated by space: ")      #eg: "1                               2       3   4   5   6"

# result = numbers.split()    #remove all white space, tab space, line spaces         #eg: ['1', '2', '3', '4', '5', '6']

# integer_list  = list(map(int, result))

# print(integer_list)
# print(type(integer_list))





# #======== in TWO  line ====================

# numbers = input("Enter numbers  seperated by space: ").split()      #eg: "1                               2       3   4   5   6"

# # result = numbers.split()    #remove all white space, tab space, line spaces         #eg: ['1', '2', '3', '4', '5', '6']

# integer_list  = list(map(int, numbers))

# print(integer_list)
# print(type(integer_list))





#======== in One  line =====================

# numbers = input("Enter numbers  seperated by space: ").split()      #eg: "1                               2       3   4   5   6"
# integer_list  = list(map(int, numbers))

integer_list  = list(map(int, input("Enter numbers  seperated by space: ").split()))

print(integer_list)
print(type(integer_list))