#=========================== String Properties ===========================  

# 1. concatenation: joining of two or more strings using ( + ) operator.

'''

print("Hello" + "World")    # HelloWorld
print("Hello" + " " + "World")  # Hello World 

'''





# 2. Indexing: accessing individual(particular/specific) characters of string using index number. Index number starts from 0 to n (n is length of string).
#(indexing always strarts from "0 to n" or "-1 to -n". Positive indexing starts from left to right and negative indexing starts from right to left)

#For positive indexing: left to right (0 to n)

'''

name = "Manoj K.C."                #(for eg: M=0, a=1, n=2, o=3, j=4, space=5, K=6, .=7, C=8, .=9)
address = "Kathmandu, Nepal"       #(K=0, a=1, t=2, h=3, m=4, a=5, n=6, d=7, u=8, comma(,)=9, space=10, N=11, e=12, p=13, a=14, l=15)

print(name[0])
print(name[6])
print(name[8])
print(name[5])

print(address[0])
print(address[2])
print(address[4])
print(address[10])
print(address[11])
print(address[13])


'''


#For negative indexing:

'''
name = "Manoj K.C."                #(for eg: M=-10, K=-4, C=-2, K=-4, space=-5)
address = "Kathmandu, Nepal"       #(for eg: K=-16, t=-14 m=-12 space=-6, N=-5, p=-3, l=-1)

print(name[-10])
print(name[-4])
print(name[-2])
print(name[-5])

print(address[-16])
print(address[-14])
print(address[-12])
print(address[-6])
print(address[-5])
print(address[-3])
print(address[-1])

'''





'''

# 3. Slicing:
            Slicing accessing a range of characters from a string using starting and ending index numbers. (substring)
            Syntax
            varName[start_index:end_index:step]

            Note: end_index is always excluded.(end_index is not included in the result),
            step = 1, by default if we don't provide any value for step.

'''


'''

name = "Manoj K.C."

print(name[0:4:1])        # 'Mano'   (from index 0 to index 3) #since end_index is excluded
print(name[0:5])          # 'Manoj'  (from index 0 to index 4) #step=1 by default
print(name[0:5:2])        # 'Mnj'    (from index 0 to index 4 with step 2)
print(name[2:5:1])        # 'noj'    (from index 2 to index 4)

print(name[0::1])        # 'Manoj K.C.' (from index 0 to end of string) #good practice, since last index number is excluded.

'''


'''

name = "Deepak"
#negative slicing:

print(name[-6::1])   


'''





'''

#4. len():
print(len(name))    #6 (total length/number of string)

city = "Kathmandu"

print("Length of string 'Kathmandu' is :", len(city))   #Length of string 'Kathmandu' is: 9

'''





'''

#5. type():
print(type(name))   #<class 'str'>   (gives the data type of variable)
print(type(city))   #<class 'str'>

'''



#=========================== reverse [notr: step ==> -ve ] ===========================

#name ="kathmandu"

#6. Reversing a string: 
#print(name[7:4:-1])    #udnamhtak  (reverses the string) 

#name = "Deepak"
#print(name[4:0:-1])       #apee   (reverses the string)

#print(name[3::-1])         #peeD   (reverses the string)




#7. id() : gives the memory address of variable.
name = "Manoj K.C."
print(id(name))