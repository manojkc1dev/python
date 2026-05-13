website = "www.facebook.com"

#result = website.removeprefix("www.")
#print(result.removesuffix(".com"))

print(website.removeprefix("www.").removesuffix(".com"))



text = "hEy BoY WHeRe are You From"

result = text.removesuffix(" From")

print(result.lower())          # example of lowercase() function
print(result.casefold())       # example of casefold() function

print(result.title())          # example of title() function

print(result.capitalize())     # example of capitalize() function

print(result.upper())          # example of upper() function
