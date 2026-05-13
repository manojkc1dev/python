"""
    Nested Dictionary:
            A nested dictionary is a dictionary that contains another dictionary as its value. It allows you to organize data in a hierarchical structure. 
          

"""




details = {
        "roll_no1": {
                        "name": "Manoj K.C.",
                        "age": 24,
                        "address": "Kathmandu"
        },
        "roll_no2": {
                    "name": "Ramesh Thapa",
                    "age": 25,
                    "address": "Lalitpur"
        },
        "college": "ABC College",
        "course": "Python Django",
        "faculty": ["Computer Science", "Information Technology", "Civil Engineering", "Mechanical Engineering"]

}

#print(details["college"])
#print(details["course"])

#print(details["roll_no1"])

#print(details["roll_no1"]["name"])
#print(details["roll_no1"]["age"])
#print(details["roll_no1"]["address"])

#print(details.get("roll_no1"))
#print(details.get("roll_no1").get("name"))

#print(details["college"])
#print(details["college"][0])
#print(details["college"][1])
#print(details["college"][2])
#print(details["college"][3])     #If the index is out of range then it gives error. So, we have to be careful while using index. We should always check the length of the string before using index.

#print(details.get("college")[0])     #This is also correct. We can use get() function to access the value of a key in the dictionary. But we have to be careful while using get() function because if the key is not found in the dictionary then it gives None and if we try to access the index of None then it gives error. So, we should always check if the key is present in the dictionary before using get() function.
#print(details.get("college")[1])
#print(details.get("college")[2])
#print(details.get("college")[3])     #If the index is out of range then it gives error. So, we have to be careful while using index. We should always check the length of

#print(details["faculty"])          #["Computer Science", "Information Technology", "Civil Engineering", "Mechanical Engineering"]
#print(details["faculty"][0])       #Computer Science
#print(details["faculty"][1][0])    #I - Information Technology

#details["faculty"].append("Electrical Engineering")
#print(details["faculty"])          #["Computer Science", "Information Technology", "Civil Engineering", "Mechanical Engineering", "Electrical Engineering"]

#details["faculty"].extend(["Electrical Engineering", "Architecture"])
#print(details["faculty"])          #["Computer Science", "Information Technology", "Civil Engineering", "Mechanical Engineering", "Electrical Engineering", "Architecture"]

details["roll_no1"]["gender"] = "Male"
print(details["roll_no1"])          #{'name': 'Manoj K.C.', 'age': 24, 'address': 'Kathmandu', 'gender': 'Male'}