details = {1, 2, 3, "Deepak", "Ram", 40.5, 0.2}

fruits = {"apple", "orange", "mango", "banana"}


#add(): only add single element into the set

# details.add(1000)
# details.add("Arjun Chaudhary")
# details.add(1,2)        #error ==> because add() only add single element into the set

# print(details)

# fruits.add("Grapes")

# print(fruits)




#update(): add set into the set
# details.update({1,"Ram", "Kathmandu"})
# print(details)

# myset = {1,"Ram", "Kathmandu"}

# details.update(myset)

# print(details)


#remove(): remove given element from the set.
# details.remove("Deepak")

# details.remove(0.2)
# details.remove("Hello")     #error==> if element not found in the set then remove() gives error

# print(details)

# print("Are you fine?")
# print("I am comming")




# #discard():  same as remove() but it does not gives error if element not found in the set.

# # details.discard("Deepak")
# details.discard("Hello")        #does not gives error
# print(details)

# print("Are you fine?")
# print("I am comming")


#pop(): remove random element from set.
#details.pop()
#print(details)

#fruits.pop()
#print(fruits)



#====================================================================================

"""

SetA = {1, 2, 3, 4}
SetB = {3, 4, 5 ,6, 7}


#union()
print(SetA.union(SetB))

print ()

#intersection()
print(SetA.intersection(SetB))

print()

#difference
print(SetA.difference(SetB))    
print(SetB.difference(SetA))

print()

#symmetric difference 
print(SetA.symmetric_difference(SetB))            #{1, 2, 5, 6, 7}        #except intersection
print(SetB.symmetric_difference(SetA))            #{1, 2, 5, 6, 7}        #except intersection

print()

#symmmetric difference update
#first find symmetric_difference set then update it into the first set.

SetA.symmetric_difference_update(SetB)
print(SetA)            #{1, 2, 5, 6, 7}            
print(SetB)            #{3, 4, 5, 6, 7}

print()

SetB.symmetric_difference_update(SetA)
print(SetB)          #{1, 2, 3, 4}
print(SetA)          #{1, 2, 5, 6, 7}

"""



#intersection_update() ==> [First intersection==> then upadate]
# first find intersection set then upadate(rakhxa) in into the first(aagadi ko) set
# set1.intersection_update(set2)

# print(set1)     #{3,4}
# print(set2)     #{3,4,5,6,7}



# set2.intersection_update(set1)

# print(set1)     #{1,2,3.4}
# print(set2)     #{3,4}


# difference_update() ==> [first difference==> then update]
## first find difference set then upadate(rakhxa) in into the first(aagadi ko) set
# set1.difference_update(set2)

# print(set1)  #{1,2}
# print(set2)  #{3,4,5,6,7}



# isdisjoint() ==> True or False 
# print(set1.isdisjoint(set2))        #False



