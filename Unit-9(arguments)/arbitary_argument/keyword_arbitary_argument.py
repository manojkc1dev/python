"""
    1. Keyword Arbitary argument: [prefiexed with **]     [**kwargs]
         #If we do not know how many number keyword arguments(values) are passed into the function,
            then we use keyword arbitary argument. 

        #Collected(stored) as a dictionary   


"""

# def display(**a):       #a = dictionary 
#     # print(a)
#     # print(type(a))

#     # print(a["id"])          #dictName["keyname"]
#     # print(a["name"])

#     # print(a.get("id"))             #dictName.get("keyName")
#     print(a.get("name"))



# display(id=1, name="Deepak", age=26, address="Ktm", msg="K xa brother")



#example[using loop]

# def display(**a):       #a = dictionary 
#     # print(a.items())

#   for k,v in a.items():         #[('id', 1), ('name', 'Deepak'), ('age', 26), ('address', 'Ktm'), ('msg', 'K xa brother')]
#     # print(k)
#     # print(v)
#     print(f"{k} = {v}")


# display(id=1, name="Deepak", age=26, address="Ktm", msg="K xa brother")





# def display(**a):       #a = dictionary 

#     for k,v in a.items():
#         # print(k)
#         # print(v)
#         print(f"{k} = {v}")




# display(id=1, name="Deepak", age=26, address="Ktm", msg="K xa brother")