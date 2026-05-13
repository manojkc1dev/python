"""
    7. Bitwise Operator: [|, &, ~]
        #Works on bits and performs bit by bit operation

       a. #Bitwise OR (|): Compares each bit of two numbers and returns 1 if at least one of the bits is 1, otherwise returns 0.
       b. #Bitwise AND (&): Compares each bit of two numbers and returns 1 if both bits are 1, otherwise returns 0.
       c. #Bitwise NOT (~): Inverts the bits of a number, changing 1s to 0s and 0s to 1s.

"""

#a = 5   # In binary: 0101
#b = 2   # In binary: 0011
c = 11  # In binary: 1011

#print(a | b)  # Bitwise OR: 0101 | 0011 = 0111 (7 in decimal)   
#print(a & b)  # Bitwise AND: 0101 & 0011 = 0001 (1 in decimal)   
#print(~a)     # Bitwise NOT: ~0101 = 1010 (-6 in decimal, because of two's complement representation) 
#print(~b)     # Bitwise NOT: ~0011 = 1100 (-3 in decimal, because of two's complement representation)  
#print(~c)     # Bitwise NOT: ~1011 = 0100 (-12 in decimal, because of two's complement representation)



#a = 11
#b = 5
#print(a | b)   # Bitwise OR: 1011 | 0101 = 1111 (15 in decimal)
#print(a & b)   # Bitwise AND: 1011 & 0101 = 0001 (1 in decimal)
#print(~a)      # Bitwise NOT: ~1011 = 0100 (-12 in decimal, because of two's complement representation)