"""  
          4. Logical operator : [or, and, not]
                # Works in boolean data.
                #Returns True or False.


            #or ==> if any one is True, then it return(gives) True, otherwise return False.

            #and ==> if all are True then only it return(gives) True, otherwise False.
            
            #not ==> just do reverse(opposite):
                    eg: True ==> False
                        False ===> True



"""
# print(True or True)     #True 
# print(False or True)    #True
# print(True or False)     #True
# print(False or False)       #False  
# print(False or False or True or False or False or False or False)  #True

# print(2>1 or 5<2)     #print(True or False)         #True 
# print(5==4 or 3==6)   #print(False or False)      #False
# print(3<2 or 5>20)    #print(False or False)      #False

# print(True and True)        #True
# print(False and True)       #False
# print(True and False)         #False
# print(False and False)        #False
# print(False and False and True and False and False and False and False)     #False


# print(3>4 and 2>1)      #print(False and True)      #False
# print(4==4 and 3==6)      #print(True and False)      #False
# print(5>2 and 20<50)        #print(True and True)       #True


# print(not True)     #False
# print(not False)    #True

# print(not 3>2)      #print(not True)        #False
# print(not 5<2)        #print(not False)       #True

# print(not (2>3 and 4<1))    #print(not (False and False)) ==> print(not False)  #True
# print(not (12>3 and 40<1))    #print(not (True and False)) ==> print(not False)  #True
# print(not (12>3 and 40<100))    #print(not (True and True)) ==> print(not True)  #False