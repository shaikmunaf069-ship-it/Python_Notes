"""#Example for int data type 
val1 = int(input("Enter val1:"))
val2 = int(input("Enter val2:"))                                  
print("val1 + val2 = " , val1 + val2) # Addition
print("val1 - val2 = " , val1 - val2) # Subtraction
print("val1 * val2 = " , val1 * val2) # Multiplication
print("val1 / val2 = " , val1 / val2) # Division
"""
#Example for String Data Type
#Concatenation of two strings 
"""first_name = input("Enter First Name: ")
last_name = input("Enter Last Name: ")
print("Full Name: ", first_name + " " + last_name)
#string repetition
print("repeated name:",first_name*3)
#string slicing
print("slice name(first 3 char:",first_name[:3])
#string length
print("length of the string is:",len(first_name))
#string conversion
print("string of upper case:",first_name.upper())
print("string of lower case:",first_name.lower())
#swap case
print("string swap case:",last_name.swapcase())"""
  


  
#OPERATERS
#operaters.py
"""a=int(input("enter number a"))
b=int(input("enter number b"))
print("addition",a+b)
print("sub,a%b)
print("exponent",a**b)

a=int(input("enter number a"))
b=int(input("enter number b"))
c=a+b
print("addition",c)
c=a-btraction",a-b)
print("multiplication",a*b)
print("division",a/b)
print("floor division",a//b)
print("modulus"
print("subtraction",c)
c=a*b
print("multiplication",c)
c=a/b
print("division",c)
c=a//b
print("floor division",c)
c=a%b
print("modulus",c)
c=a**b
print("exponent",c)"""
 
#Data Types
""" string ,interger,float,boolean,
complex,list,couple,set,frozen set,
dictionary,bite,array,range,none"""

#Definitions
"""Integer (int):
Single character, usually stored as a numeric ASCII or Unicode value.
Example: 'A', 'z', '7'

String (str):
Sequence of characters (words, sentences).
Example: "Hello World"

Boolean (bool):
True or False values.

Array:
Collection of elements of the same data type stored in contiguous memory.
Example: [1, 2, 3, 4]

List:
Ordered collection of elements (can hold different
types in some languages like Python).
Example: [1, "two", 3.0]

Tuple:
Immutable ordered collection of elements.
Example: (1, "two", 3.0)

Set:
Unordered collection of unique elements.
Example: {1, 2, 3}

Dictionary (Map, HashMap):
Collection of key-value pairs.
Example: {"name": "Alice", "age": 25}

Null / None: 
      Represents the absence of a value.

Pointer:
      Stores the memory address of another 
      variable (common in C/C++).

Object (Class Instance):
     An instance of a user-defined class or  
    data structure  with attributes and methods."""


"""A="Munaf"  #string Data Type
B=25       #integer data type
C=25.7     #float data type
D=True     #Boolean data type
E=20+1j    #Complex data type
F=["Munaf",223,35.8,True]
G={'name':'munaf', 'age':'19','Year':'2025'}"""

#Write a programme to print highest value in a given list
# where is the list a:

a = [10, 12, 16, 19, 44, 55, 23, 45]
b = 0
for i in range(len(a)):
    if a[i] >b:
        b=a[i]

        print(b)
# Using the built-in max() function
#ighest_value = max(a)
#rint("The highest value in the list is:", highest_value)
