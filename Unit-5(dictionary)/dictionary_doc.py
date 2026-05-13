"""

    Dictionary
            # collection of data which is stored in key-value pair, where each key is unique and mapped to a specific value.
            # It is mutable, ordered, and do not allow duplicate value.

            syntax:
            dictName = {
                     key1:value1,
                     key2:value2,
                     key3:value3,
                     ...........

            
            }

"""


'''

#example:
details = {
            "id": 1,
            "name": "Manoj K.C.",
            "address": "Kathmandu",
            1:"Math",
            2:"Hello",
            3.5:500,
            (1,2,3):"Suresh Bist"
#            [1,2]:mail.    # it shows error because key is mutable

}

print(details)
print(type(details))

'''


#=======================================================================================


details = {
            "id": 1,
            "name": "Manoj K.C.",
            "address": "Kathmandu",

}



'''

#================================ access specific(individual) value =====================

print(details["id"])              #dictName["keyName"]
print(details["name"])            #Manoj K.C.
print(details["address"])         #Kathmandu
print(details[age])               #error ==> If any key is not found in dictionary, then this [] technique(method) shows error


#================================= access entire dictionary ==============================

print(details)


#=========== access specific(individual) value =====================
# print(details["id"])    #1                #dictName["keyName"]
# print(details["name"])  #Deepak Baij
# # print(details["age"])       #error ==> If key is not found in dictionary, then this [] technique(method) shows error


# # print("Kata xau timi")
# # print("Are you fine")







#================== add new key-value pair  =====================
#If key is not present in the dictionary, then only add new key-value pair. Otherwise only update(change) value of that key.

# details["age"] = 26      #dictName["key"]  = value
# details["name"] = "Ram"

# print(details)







#================== update key-value pair  =====================
#If key is present in the dictionary, then only update value of that key. Otherwise add new key-value pair.

# details["name"] = "Ram"
# details["age"] = 26      #dictName["key"]  = value


# print(details)




#================= delete key-value pair ====================
# "del" statement is used to delete key-value pair from the dictionary

del details["id"]

print(details)

'''