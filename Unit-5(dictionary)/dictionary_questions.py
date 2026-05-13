#Given dictionary is:

user_profile = {
    "name": "Alice",
    "age": 28,
    "location": {
        "city": "New York",
        "zip_code": 10001,
        "coordinates": {
            "lat": 40.7128,
            "lon": -74.0060
        }
    },
    "skills": ["Python", "Machine Learning", "Data Analysis"],
    "projects": {
        "project1": {
            "title": "Sales Forecasting",
            "year": 2024,
            "tech1": ["Python", "Pandas", "Scikit-Learn"]
        },
        "project2": {
            "title": "Chatbot System",
            "year": 2023,
            "tech2": ["Python", "NLTK", "Flask"]
        }
    }
}

'''
#Print the following output:

Output:
New York
40.7128
Pandas
Chatbot System
'''


print(user_profile["location"]["city"])
print(user_profile["location"]["coordinates"]["lat"])
print(user_profile["tech1"][1])
print(user_profile["projects"]["project2"]["title"])



'''

Q. 1) Given dictionary is
product = {
    "name": "Laptop",
    "price": 65000,
    "in_stock": True,
    "brand": "Dell",
    "tags": ["electronics", "computer"],
}

a) Write a program to print following output:

Output:
Laptop
65000
True
Computer

b) Add a key- value pair in the dictionary
eg: model_number  = AA099

c) also add another dictionary into the given dictionary.
eg: 
newDict = {
    "color" : ["black", "silver", "white"],
    "marked_price" : 80000
    
}





Q.2) Given list is : 
car_info = {
    "model_name": "Honda City",
    "year_of_manufacture": 2022,
    "mileage_kmpl": 17.8,
    "available_colors": ["blue", "white"],
    "dimensions_m": (4.4, 1.7, 1.5),
    "engine_details": {
        "engine_type": "i-VTEC",
        "cylinders": 4
    }
}

a. print(access) the following output:
output:
2022
(4.4,1.7,1.5)
1.7
['blue','white']
blue
{'engine_type':'i-VTEC', 'cylinders':4}
i-VTEC
4

b. delete "Honda City" from dictionary.

c. upate :
mileage_kmpl(i.e. change the value of mileage_kmpl)
eg: mileage_kmpl = 22.5

and also update the value of "engine_type" 

d. print all the keys, values and key-value pairs.
e. access every value from given dictionary using function.





Q.3) WAP that creates a dictionary named "restaurant". Take values (name, year_opened, location, contact, rating) as input from user and add these all into the dictionary "restaurant".

'''