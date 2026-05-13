"""
     1. Positional Arbitary argument[*args]: pref(*) 

        # If we do not know how many numbers of postional arguments(values) are passed into the function, then we use
        postional arbitary argument.

        #collected(stored) output as a tuple.



        #or



Positional arguments are the most common type of arguments in Python. They are defined in the function definition and are passed to the function in the order they are defined. When you call a function, you must provide the arguments in the same order as they are defined in the function. If you do not provide the arguments in the correct order, you may get unexpected results or errors. For example, if you have a function that takes two arguments, `name` and `age`, and you call the function with the arguments in the wrong order, you may get an error or the function may not work as intended. It is important to understand the order of positional arguments and to provide them correctly when calling a function.



"""
#1. Positional Arbitary argument[*args]: pref(*) 

#Function Definition
def display(*a):
    # print(a)
    # print(type(a))

    print(a[0])
    print(a[1])
    print(a[2])
    print(a[3])
    print(a[4])
    print(a[5])


#Function calling
display(1, "Deepak", 26, "Ktm", 70.5, "True", "Hello k xa khabar")





# #Function Definiton
# def display(*a):   #a = (1, "Deepak", 26, "Ktm", "messi", "hello", 10, 29)
#     print(a)
#     print(type(a))


# #Function calling
# display(1, "Deepak", 26, "Ktm", "messi", "hello", 10, 29)


# #example2:
# #Function Definiton
# def display(*a):   #a = (1, "Deepak", 26, "Ktm", "messi", "hello", 10, 29)
#     print(a[0])         #a[index]
#     print(a[1])
#     print(a[2])


# #Function calling
# display(1, "Deepak", 26, "Ktm", "messi", "hello", 10, 29)




#example3: using loop

# #Function Definiton
# def display(*a):   #a = (1, "Deepak", 26, "Ktm", "messi", "hello", 10, 29)
#     for i in a:
#         print(i)

# #Function calling
# display(1, "Deepak", 26, "Ktm", "messi", "hello", 10, 29)
