""" 
    3. Default Argument:
        # Parameter that also have default value.
        # if value(argument) is passed then that argument is stored into the parameter, otherwise use default value.

        #default values are always written in the last.


"""

#Function Definition
def display(name, age, address, college_name = "NCE"):        #eg: name=Deepak, age=26, address=Kathmandu
    print(f"Student Name = {name}")
    print(f"Student Age = {age}")
    print(f"Student Address = {address}")
    print(f"Student College Name = {college_name}")



#Function Calling
# display("Deepak", 26, "Kathmandu") 
# display("Deepak", 26, "Kathmandu", "Himalayan College") 

# display(name="Deepak", age=26, address="Bhaktapur")
#display(name="Deepak", age=26, address="Bhaktapur", college_name="Himalayan Clz")