
#========================= Upper(), Lower() =========================

'''
name = "Deepak kumar bAij"
address = "Kathmandu"


#upper(): capital letters for all characters in a string
print(name.upper())        # 'DEEPAK'
print(name)

myvar = name.upper()
print(myvar)

#lower(): small letters for all characters in a string
print(name)
print(name.lower())        # 'deepak'

'''


#========================= Casefold(), Capitalize(), Title() =========================


'''

#casefold(): more aggressive lower case conversion, used for caseless matching
print(name.casefold())     # 'deepak'  

#Capitalize(): first character in upper case and rest in lower case
print(name.capitalize())   # 'Deepak'

#title(): first character of each word in upper case and rest in lower case
print(name.title())        # 'Deepak Kumar Baij'

'''



#========================= Startswith(), Endswith() =========================



'''

#startswith(): checks if the string starts with the specified prefix

print(name.startswith("D"))        # True
print(name.startswith("d"))        # False
print(name.startswith("Deep"))     # True
print(name.startswith("deep"))     # False  


#endswith(): checks if the string ends with the specified suffix

print(name.endswith("j"))          # True
print(name.endswith("J"))          # False
print(name.endswith("baij"))      # False
print(name.endswith("bAij"))      # True    

'''



#========================= Strip(), Lstrip(), Rstrip()=========================



'''

message = "!!!!!!!!!!Hel!!!!!lo!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!"

#strip(), rstrip(), lstrip():

print(message.strip("!"))    #removes all "!" from both sides
print(message.lstrip("!"))   #removes all "!" from left side
print(message.rstrip("!"))   #removes all "!" from right side

'''



#======================== RemovePrefix(), RemoveSuffix() =========================



"""

#removeprfix(), removesuffix()
name = "!!Manoj!!!!"

print(name.removeprefix("!"))  # removes exact "!" from left side
print(name.removesuffix("!"))  # removes exact "!" from right side

print(name.removeprefix("!!"))      # removes exact "!!" from left side
print(name.removesuffix("!!!!"))    # remove exact "!!!!" from right side

example:

website = "www.facebook.com"

#result = website.removeprefix("www.")
#print(result.removesuffix(".com"))

print(website.removeprefix("www.").removesuffix(".com"))

"""



'''

#========================= Replace() =========================


name = "Deepak123"
address = "Kathmandu"
msg = "@Deepak"
hello = "123456"

#replace()
# print(name.replace("D", "X"))   #Xeepak
# print(name.replace("Dee", "Y"))     #Ypak
# print(name.replace("Xee", "Ram"))     #Deepak   #if not exit then give orginal String

#isdigit()  ==> Return(Gives) True or False
#Only return True if that string is completly digit
# print(name.isdigit())       #False

# name = "12345"
# print(name.isdigit())       #True

#isalpha() ==> Only Retun True if that string contains only alphbet, otherwise return False
# print(name.isalpha())       #False
# print(address.isalpha())    #True
# print(msg.isalpha())    #False



#isalnum(): Return True if (alphabet, or numbers or both alphabet+numbers)
# print(name.isalnum())       #True
# print(address.isalnum())    #True
# print(msg.isalnum())        #False
# print(hello.isalnum())        #True
#=================================
name = "Manoj K.C."
address = "Kathmandu"
age = "23"
weight = 70.5
email = "kcmanoj2135@gmail.com"

#replace() function

print(name.replace("M" , "S" ))        #Sanoj K.C.
print(address.replace("Kath" , "Pokh" ))   #Pokhnadu
print(email.replace("gmail.com" , "yahoo.com" ))   #kcmanoj

#isdigit() function ==> Return(Gives) True or False
#Only return True if that string is completly digit

print(name.isdigit())       #False
print(address.isdigit())    #False
print(age.isdigit())       #True
print(str(weight).isdigit())    #False . Since weight is float, we need to convert it into string first using str() function



'''


'''

#========================= Center =========================

#center():
name = "Manoj"

print(name.center(11))       # spaces will be added to left and right side
print(name.center(15))   #   Manoj
print(name.center(20, "*"))  # *******Manoj********
print(name.center(25, "0"))  # 0000000Manoj000000

'''



print()



#========================= very important function =========================

#split() ==> breaks the string from given separator and returns list of strings

name = "Manoj"

print(name.split("n"))   #by default space is separator
print(name.split("a"))
print(name.split("o"))
print(name.split("j"))

print()

address = "Kathmandu"
print(address.split())    #default separator is space
print(address.split("a"))
print(address.split("t"))
print(address.split("n"))
print(address.split("e"))       

print()

teacher = "Deepak"
print(teacher.split('e'))          #default separator is space   

print()

fullname = "                 Manoj            khatri            "
print(fullname.split())    #remove all white apace, tabspace, linespace and return list of words



