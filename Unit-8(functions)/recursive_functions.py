"""

    4. Recursive Functions
        The function that call itself again and again is called recursive function. 
        
        #A recursive function typically consists of two main components: a base case that stops the recursion and a recursive case that continues to call the function until the base case is reached.

        syntax:
        #Function definition
        def functionName():
            #body
            functionName()   #recursive call

        #function calling
        functionName()


"""


#example1:
def show(n): #n = 4
    print("Hello I am backend developer", n)
    if n == 1:
        return
    show(n-1)

show(4)