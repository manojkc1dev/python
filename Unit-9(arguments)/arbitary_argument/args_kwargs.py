"""

        *args and **kwargs:
            #combination of positional arbitary arguments and keyword arbitary arguments.


"""


#Function definition
def display(*args, **kwargs):
    # print(args)
    # print(type(args))

    # print(kwargs)
    # print(type(kwargs))

    for k in args:
        print(k)

    for k, v in kwargs.items():
        # print(k)
        # print(v)
        print(f"{k} = {v}")

#function calling
display(1,2,3,4,5,6,7,id="Deepak", age= 26, address="ktm", weight=75.5, height=5.7)