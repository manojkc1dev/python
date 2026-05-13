""""

    Tuple:
    - A tuple is an ordered collection of elements, similar to a list, but it is immutable (cannot be changed after creation).
    - Tuples are defined using parentheses () and can contain elements of different data types.
    - Since tuples are immutable, they do not have methods that modify the tuple (like append(), remove(), etc.), but they do have methods that return new tuples (like count() and index()).
    - Tuples are often used to group related data together and can be used as keys in dictionaries, unlike lists.
    - Example of a tuple:

        my_tuple = (1, "Hello", 3.14, [1, 2, 3])
        print(my_tuple)  # Output: (1, "Hello", 3.14, [1, 2, 3])
    - Accessing elements in a tuple is done using indexing and slicing, similar to lists.
        print(my_tuple[0])  # Output: 1
        print(my_tuple[1:3])  # Output: ("Hello", 3.14)
    - Tuples can be used to return multiple values from a function, and they can be unpacked into variables:
        def get_coordinates():
            return (10, 20) # returns a tuple with two values


    Tuple Methods:
    - count(): This method returns the number of times a specified value appears in the tuple.
        my_tuple = (1, 2, 3, 2, 4)
        print(my_tuple.count(2))  # Output: 2
    - index(): This method returns the index of the first occurrence of a specified value in the tuple. If the value is not found, it raises a ValueError.
        my_tuple = (1, 2, 3, 4, 5)
        print(my_tuple.index(3))  # Output: 2
        print(my_tuple.index(6))  # This will raise a ValueError since 6 is not in the tuple.

        # Note: If count() is used to check for the word that is not present in the tuple, it will return 0 instead of raising an error.
        my_tuple = (1, 2, 3, 4, 5)
        print(my_tuple.count(6))  # Output: 0

"""