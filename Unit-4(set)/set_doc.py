""""

        Set: 
            A set is an unordered collection of unique elements(items). Sets are mutable, unordered meaning you can add or remove elements from them. However, they do not allow duplicate values.
            
            It is defined using curly braces {} or the set() constructor.
            Example of a set:
            my_set = {1, 2, 3, "Hello", 3.14}
            print(my_set)  # Output: {1, 2, 3, "Hello", 3.14}
            # Note: The order of elements in a set is not guaranteed, and it may change when you print the set.
            # Sets do not support indexing or slicing because they are unordered collections.

            # You can add elements to a set using the add() method and remove elements using the remove() or discard() methods.
            my_set.add(4)
            print(my_set)  # Output: {1, 2, 3, "Hello", 3.14, 4}
            my_set.remove(2)
            print(my_set)  # Output: {1, 3, "Hello", 3.14, 4}
            my_set.discard(5)  # This will not raise an error even though 5 is not in the set.
            print(my_set)  # Output: {1, 3, "Hello", 3.14, 4}

            # Sets also support set operations like union, intersection, difference, and symmetric difference.
            set1 = {1, 2, 3}
            set2 = {3, 4, 5}
            print(set1.union(set2))  # Output: {1, 2, 3, 4, 5}
            print(set1.intersection(set2))  # Output: {3}
            print(set1.difference(set2))  # Output: {1, 2}
            print(set1.symmetric_difference(set2))  # Output: {1, 2, 4, 5}

"""


'''
my_set = {100, 200, 300, 400, 500, 100, 200, 300}   #duplicate values will not be stored in set
details = {1, 2, 3, "Deepak", "Ram", 40.5, 0.2, False, True, 0, 1}   #different data types of elements can be stored in set, but duplicate values will not be stored in set

print(my_set)  #Output: {100, 200, 300, 400, 500}   #duplicate values will not be stored in set

print(details) 


#Note: It internally takes "True", "False" as "1", "0" so it only gives one value which comes first either "True" or "1" and "False" or 0


'''


#=================================== How to create Empty Set =============================

my_set = set()             # my_set = {} detects as dictionaries since, there are two similar type ie. dictionaries and set.
print(type(my_set))
