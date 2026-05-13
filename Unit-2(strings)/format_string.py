name = " Deepak "
age = 26
weight = 70.5

#normally
print("My name is ", name)
print("My age is ", age)
print("My weight is ", weight)

print()

print("My name is " + name + ", My age is " + str(age) + " years and my weight is " + str(weight) + " kg.")


print()


#1. % string:[old way of formatting string]
print("My name is %s, My age is %i years and my weight is %.2f kg." % (name, age, weight))


print()


#2.  .__format__ method:[moderate way of formatting string]
print("My name is {}, My age is {} years and my weight is {} kg.".format(name, age, weight))


print()


#3. f-string: [new way of formatting string - python 3.6+]
print(f"My name is {name}, My age is {age} years and my weight is {weight} kg.")

print()

print(f"My name is {name}")
print(f"My age is {age} years")
print(f"My weight is {weight} kg.")