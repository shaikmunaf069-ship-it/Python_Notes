#Higher Order Functions
#map()
#applies a function to all the items in an input list (or any iterable)
def square(x):
    return x * x
numbers = [1, 2, 3, 4, 5]
squared = list(map(square, numbers))
print(squared)  # Output: [1, 4, 9, 16, 25]

#filter()
#filters items out of an input list (or any iterable) based on a function that returns
#True or False
def is_even(x):
    return x % 2 == 0   
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(is_even, numbers))
print(even_numbers)  # Output: [2, 4]

#reduce()
#reduces a list (or any iterable) to a single value by applying a function cumulatively
#to the items in the list
from functools import reduce
def add(x, y):
    return x + y
numbers = [1, 2, 3, 4, 5]
sum = reduce(add, numbers)  
print(sum)  # Output: 15