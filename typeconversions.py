#TYPE CONVERSIONS:
#  Type conversion is the process of changing a value from one data type 
# (like an integer or a string) to another.

#1.List ---> Tuple
#Use a tuple when the data type should not be changed.
my_list = [1,2,3,4]
my_tuple = tuple(my_list)
print(my_tuple)
print(type(my_tuple))

#2. Tuple ---> List
#Use a tuple when you need to modify the elements later.
my_tuple = (5,6,7)
my_list = list(my_tuple)
print(my_list)
print(type(my_list))

#3. List ---> Set(Remove Duplicates)
#Use a set when only unique values are needed
my_list = [1,2,2,3,3,4]
my_set = set(my_list)
print(my_set)
print(type(my_set))

#4. Set ---> List
#When you want to apply indexing or preserve order.(after converting to list)
my_set = {10,20,30}
my_list = list(my_set)
print(my_list)
print(type(my_list))

#5. Dictionary ---> List of Keys
student = {'name':'Munaf', 'age':19, 'grade':'A'}
keys_list = list(student.keys())
print(keys_list)
print(type(keys_list))

#6. Dictionary ---> List of Values
student = {'name':'Munaf', 'age':19, 'grade':'A'}
values_list = list(student.values())
print(values_list)
print(type(values_list))

#7. Dictionary ---> List of all items
student = {'name':'Munaf', 'age':19, 'grade':'A'}
items_list = list(student.items())
print(items_list)
print(type(items_list))