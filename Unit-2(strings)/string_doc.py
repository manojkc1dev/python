"""

    String:
        String is a sequence data type which is immutable, immutable means we cannot change the content of string after its creation.
        i.e., We cannot change individual characters of string but we can access the character of string using index number.

        # String is created by using single quotes(' ') or double quotes(" ") or triple quotes(''' ''') or (""" """).
        for example:
        name = 'Manoj'
        name = "Manoj"
        name = '''Manoj'''

"""

name = 'Manoj'
name1 = "Manoj"
name2 = '''Manoj'''
name3 = """Manoj"""

print(name)
print(type(name))

print(name1)
print(type(name1))

print(name2)   
print(type(name2))  

print(name3)
print(type(name3))  


#================================ Why these multiple Representations of string? ==============================

#message = 'What's your name?'                      # invalid
#message = "What's your name?"                     # valid
#message = """What's your name?"""                 # valid
#message = '''What's your name?'''                 # valid

#print(message)

second_message = 'He said, "Hello! How are you?"'   # valid
second_message = """He said, "Hello! How are you?""" # valid
second_message = '''He said, "Hello! How are you?"''' # valid

print(second_message)