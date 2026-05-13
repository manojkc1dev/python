details = {
            "id": 1,
            "name": "Manoj K.C.",
            "address": "Kathmandu",
            "age": 24,
            "weight": 70.5

}


#values(): Returns(gives) all the values of dictionary
#print(details.values())


#keys(): Returns(gives) all the values of dictionary
#print(details.keys())


#items(): Returns(gives) all key-value pair in the form of tuple
#print(details.items())


#get(): Returns(gives) the value of given key 
#print(details.get("id"))
#print(details.get("gender"))          #If the key is not found then this function doesn't give error
#print(details.get("gender", "Key is not found in the dictionary"))
#print(details.get("age", "Key is not found in the dictionary"))

#print("Hello world")
#print("How are you?")



#update(): add dictionary(key-value pair) to the existing dictionary.
#Note: If the key is already present in the dictionary then it updates the value of that key.
#details.update({"gender": "Male", "height": 5.6, "name": "Manoj Khatri"})
#print(details)
'''
mydict = {
            "gender": "Male",
            "height": 5.6,
            "name": "Manoj Khatri"
}

details.update(mydict)
print(details)

'''



#setdefault(): add new key-value pair to the dictionary if the key is not already present in the dictionary. If the key is already present in the dictionary then it doesn't update the value of that key.
#Note: if that key is already present in the dictionary then it returns the value of that key. If the key is not already present in the dictionary then it adds that key-value pair to the dictionary and returns the value of that key.
#this function only takes one key-value pair at a time. It doesn't take multiple key-value pair at a time.[ie. 2 arguments]

#details.setdefault("gender", "Male")
#print(details)



#pop(): removes the key-value pair of given key and returns the value of that key. If the key is not found in the dictionary then it gives error.
#details.pop("id")
#print(details)

#details.pop("gender")   #If the key is not found in the dictionary then it gives the default value that we have given as second argument. If we don't give default value as second argument then it gives error.
#print(details)


#popitem(): removes the last key-value pair from the dictionary and returns that key-value pair in the form of tuple. If the dictionary is empty then it gives error.

#details.popitem()
#print(details)

'''
#copy(): returns a shallow copy of the dictionary. It doesn't take any argument.
details_copy = details.copy()
print(details_copy)
results = details_copy.popitem()
print(results)
print(details_copy)
'''



#clear(): removes all the key-value pair from the dictionary. It doesn't take any argument.
details.clear()            #This function doesn't return anything. It just clears the dictionary.Gives empty dictionary.
print(details)
