#What is an Array?
#      An array is a data stucture that stores multiple items of the same
#  data type in a continous memory   or
# An array is a collection of similar data type.

#Advantages of Arrays:
#-Fixed Data Type
#-Fasty Access
#-Better for numerical data 
#-Suitable for low-level operation

#Example:1. Create Integer Array
import array
numbers = array.array('i',[1,2,3,4,5])
print(numbers)

#Example:2. Create Float Array
import array
floats = array.array('f',[1.1,2.2,3.3])
print(floats)

#Important Note:
#-array is not designed for full stings (only single characters)
#-for multiple strings, use lists instead of arrays
 
#OPERATIONS OF ARRAYS:
#1.Accessing Elements(indexing)
import array
nums = array.array('i',[10,20,30,40])
print(nums[0])
print(nums[2])

#2.Slicing Arrays 
import array 
nums = array.array('i',[10,20,30,40,50])
print(nums[1:4])
print(nums[::-1])

#3. Adding Elements
import array 
nums = array.array('i',[1,2,3])
nums.append(4)
print(nums)

#4.Removing and inserting elements
#Insert at specific index ---> .insert(index,value)
nums = array.array('i',[1,2,3,4])
nums.insert(1,10)
print(nums)

nums = array.array('i',[1,2,3,4,10])
nums.remove(10)
print(nums)

#Remove element by index:
nums = array.array('i',[1,2,3,4])
del nums[0]
print(nums)

#Basic Operations on Arrays
nums = array.array('i',[1,2,3,4,5,6])
print(len(nums))
print(sum(nums))
print(max(nums))
print(min(nums))


