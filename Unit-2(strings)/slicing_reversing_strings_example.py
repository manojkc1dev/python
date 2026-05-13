#slicing examples:

myStr = "Hello K xa brother"
#(H=0, e=1, l=2, l=3, o=4, space=5, K=6, space=7, x=8, a=9, space=10, b=11, r=12, o=13, t=14, h=15, e=16, r=17)

print(myStr[0:5:1])      # Hello
print(myStr[0:10:1])     # Hello K xa
print(myStr[0::1])     # Hello K xa brother 
print(myStr)           # Hello K xa brother    
print(myStr[6:10:1])     # K xa
print(myStr[9:5:-1])     # ax K
print(myStr[4::-1])      # olleH
print(myStr[17:10:-1])    # rehtorb
print(myStr[15:11:-1])    # roth
