#Example code for startswith() and endswith() methods in Python

address = "Lalitpur"

print(address.startswith("L"))        # True
print(address.startswith("l"))        # False
print(address.startswith("La"))       # True
print(address.startswith("la"))       # False

print(address.endswith("r"))          # True
print(address.endswith("R"))          # False
print(address.endswith("pur"))       # True
print(address.endswith("Pur"))       # False