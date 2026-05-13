""" 
    2. Keyword Argument:
        # Argument(value) passed with parameter name, order(position) does not matter.


    #or



    It is also known as named argument because we pass the value with parameter name.

"""


#Function Definition
def display(name, age, address):        #eg: name=Deepak, age=26, address=Kathmandu
    print(f"Student Name = {name}")
    print(f"Student Age = {age}")
    print(f"Student Address = {address}")



#Function Calling
# display(name="Deepak", age=26, address="Kathmandu")
display(age=26, address="Kathmandu", name="Deepak")