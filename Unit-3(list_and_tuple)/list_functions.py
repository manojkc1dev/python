num = [100, 200, 100, 500, 300, 200]
fruits = ["apple", "mango", "banana", "apple", "orange"]



#append(): add single element into the list
# num.append(9000)
# num.append("Deeepak")
# print(num)

# fruits.append("Grapes")
# print(fruits)


#extend(): add list into the list
# num.extend([400, 5000, 60000, 7999])    #[100, 200, 100, 500, 300, 200, 400, 5000, 60000, 7999]  
# print(num)
# num.extend([10.5, 30.2])    #[100, 200, 100, 500, 300, 200, 10.5, 30.2]
# fruits.extend(["pineapp", "gauva", "cherry"])   #['apple', 'mango', 'banana', 'apple', 'orange', 'pineapp', 'gauva', 'cherry']
# print(fruits)

# myList = ["pineapp", "gauva", "cherry"]
# fruits.extend(myList)
# print(fruits)           #['apple', 'mango', 'banana', 'apple', 'orange', 'pineapp', 'gauva', 'cherry']


# num = [100, 200, 100, 500, 300, 200]
# fruits = ["apple", "mango", "banana", "apple", "orange", "avocado", "ball"]

#sort(): sort in accending order
# num.sort()          #[100, 100, 200, 200, 300, 500]
# num.sort(reverse=False)     ##[100, 100, 200, 200, 300, 500]
# print(num)

# fruits.sort()
# print(fruits)       #['apple', 'apple', 'avocado', 'ball', 'banana', 'mango', 'orange']


#sort(reverse=True):    sort in descending order
# num.sort(reverse=True)      
# print(num)              #[500, 300, 200, 200, 100, 100]


# #reverse(): reverse the list
# num.reverse()           #[200, 300, 500, 100, 200, 100]
# print(num)




#remove() ===> remove the first occurrence element(value) from the list
# num.remove(100)
# num.remove(300)
# print(num)

# fruits.remove("apple")          # #['mango', 'banana', 'apple', 'orange'] 
# fruits.remove("mango")          #['apple', 'banana', 'apple', 'orange']
# fruits.remove("grapes")    #error ==> gives error if that element(data/value) is not present in the list
# print(fruits)  



#pop() ===> remove element of given index
# num.pop(0)              #[200, 100, 500, 300, 200, 100, 50000, 100]
# num.pop(4)              #[200, 100, 500, 300, 100, 50000, 100]
# print(num)

# fruits.pop(0)           #['mango', 'banana', 'apple', 'orange']
# print(fruits)

# fruits.pop()    #if index not given, then it remove last element of the list
# print(fruits)       #['apple', 'mango', 'banana', 'apple']





#insert(index, element) ===> add element at given index
# num.insert(0, "Ram")        #['Ram', 100, 200, 100, 500, 300, 200, 100, 50000, 100]
# num.insert(2, "Gopal")        #[100, 200, 'Gopal', 100, 500, 300, 200, 100, 50000, 100]
# num.insert(5, 9000000)          #[100, 200, 100, 500, 300, 9000000, 200, 100, 50000, 100]
# print(num)


#clear(): clear the list[i.e. remove all elements from the list] / or make empty list
# num.clear()
# print(num)

# fruits.clear()
# print(fruits)



# num = [100, 200, 100, 500, 300, 200, 100, 50000, 100]
# fruits = ["apple", "mango", "banana", "apple", "orange"]






#============= function that does not change orginal list =================
#count(): Return(gives) the total number of given element present in the list.
# print(num.count(100))

# result = num.count(100)
# print(result)

# print(f"total number of 100 present in list = {num.count(100)}")

# result = num.count(100)
# print(f"total number of 100 present in list = {result}")



num = [100, 200, 100, 500, 300, 200]
fruits = ["apple", "mango", "banana", "apple", "orange"]

#copy() ===> copy the list
# print(num.copy())     ##[100, 200, 100, 500, 300, 200, 100, 50000, 100]

# result = num.copy()         #[100, 200, 100, 500, 300, 200, 100, 50000, 100]
# print(result)

#sorted()  : sorted(listName)===> sort the list in accending order but it does change(sort) orginal list
# print(sorted(num))        #100, 100, 100, 100, 200, 200, 300, 500, 50000]

# result = sorted(num)            #100, 100, 100, 100, 200, 200, 300, 500, 50000]
# print(result)           

# print(sorted(num))
# result = sorted(num)
# print(result)

# result = num.copy()
# result.sort()
# print(result)
# print(num)