class Student:
    #constructor(special method/function- used to initialize the object)
    def __init__(self, name, age, address, office):
        self.name = name                #properties(attributes/variable)
        self.age = age
        self.address = address
        self.office = office



    #methods
    def display(self):
        print(f"Student name = {self.name}")
        print(f"Student age = {self.age}")
        print(f"Student address = {self.address}")
        print(f"Student office = {self.office}")



#creating object

# s1 = Student("Manoj", 24, "kathmandu")
# s1.display()


# s2 = Student("Deepak", 26, "kathmandu", "sajhainfotech")
# s2.display()






#======================= calling (accessing) the properties (attributes/variable) ========================

s3 = Student("Manoj", 24, "kathmandu", "Freelancing")

print(s3.name)
print(s3.age)
print(s3.address)
print(s3.office)
