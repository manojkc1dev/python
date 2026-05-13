class Department:
    #properties
    def __init__(self, id, name, contact, address, age):
        self.id = id
        self.name = name
        self.contact = contact
        self.address = address
        self.age = age 


    #methods
    def show(self):
        print(f"department id = {self.id}")
        print(f"department name = {self.name}")
        print(f"department contact = {self.contact}")
        print(f"department address = {self.address}")

    def display(self):
        print(f"department age = {self.age}")



# #creating object and calling method
# d1 = Department(1005, "SajhaInfo Tech", 980000000, "Koteshwor", "10 years of estd.")
# d1.show()

# d1.display()


#print value attributes
d1 = Department(1005, "SajhaInfo Tech", 980000000, "Koteshwor", "10 years of estd.")

print(d1.id)
print(d1.name)
print(d1.contact)
print(d1.address)
print(d1.age)


