"""

#============================= Unpacked Tuple =============================

# Unpacking a tuple means assigning each element of the tuple to a separate variable.
# Example:
coordinates = (10, 20, 30)
x, y, z = coordinates
print(x)  # Output: 10
print(y)  # Output: 20
print(z)  # Output: 30

# If the number of variables doesn't match the number of elements in the tuple, it raises a ValueError.
# Example:
# coordinates = (10, 20, 30)
# x, y = coordinates   # This will raise a ValueError because there are more elements than variables.

"""



#============================= Questions on Unpacked Tuple =============================

'''

#Q.1) Write a program to create a tuple of three elements and unpack it into three variables, then print the variables.
my_tuple = (100, 200, 300)
a, b, c = my_tuple
print(a)
print(b)
print(c)    




#Q.2) Given: a, *b = 1, 2, 3, 4, 5, "Deepak", "Kathmandu"

a, *b = 1, 2, 3, 4, 5, "Deepak", "Kathmandu"

print(a)            #Output: 1
print(type(a))      #Output: <class 'int'>

print(b)            #Output: 2 3 4 5 Deepak Kathmandu
print(type(b))      #Output: <class 'list'>


'''

#Q.3) Given: *a, b, c = 1, 2, 3, 4, 5, "Deepak", "Kathmandu"

*a, b, c = 1, 2, 3, 4, 5, "Deepak", "Kathmandu"

print(a)            #Output: list of all elements except last element
print(type(a))      #Output: <class 'list'>

print(b)            #Output: last element of tuple
print(type(b))      #Output: <class 'str'>

print(c)            #Output: second last element of tuple
print(type(c))      #Output: <class 'str'>
