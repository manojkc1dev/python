"""
    IdentityOperator: [is, is not] operator for identity comparison.
        #Identity operator is used to check whether two operands are same or not.
        #Returns True if both operands are same otherwise return False.
        a. is
        b. is not


    #Note: Conditions for identity operator:
        #Value must be mutable (like list, set, dict) and not immutable (like int, float, str, tuple).
        #Value(data) must be same.

"""

a = [1, 2, 3]
b = [4, 5, 6]
c = [1, 2, 3]
d = [3, 2, 1]
e = a

#print(a ==e)   #True
#print(a == d)   #False
#print(a is c)   #False
#print(a is not c)   #True   

#print("Checking memory address of a, b and c")
#print(id(a))   #140353303644224
#print(id(b))   #140353303644288
#print(id(c))   #140353303644352
#print(id(e))   #140353303644224


#example 2
a = 1234567890
b = 1234567890
c = 20

#print(a is b)   #True
#print(a is c)   #False
#print(a is not c)   #True  

#print(id(a))   #140353303644224
#print(id(b))   #140353303644224
#print(id(c))   #140353303644288 


a = [1,2,3]
print(id(a))   #140353303644224
a = [2,3,1]
print(id(a))   #140353303644288

print(a is a)   #True