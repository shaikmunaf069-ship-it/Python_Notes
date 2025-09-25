#1.
#Create an array of integers and print the first element and the last 
# element using indexing
import array
nums = array.array('i',[1,9,15,39,69])
print("First Element: ",nums[0])
print("Last Element: ",nums[-1])
#print(nums[0])
#print(nums[-1])


#2.
#Print the elements from index 2 to 5
#(inclusive of index 2,exclusive of index 5)
import array 
arr = array.array('i',[10,20,30,40,50,60,70])
slice_arr = arr[2:5]
print("Sliced Array: ",slice_arr)

#3.
#Slice with negative numbers
import array 
nums = array.array('i',[10,20,30,40,50,60,70])
slice_arr = arr[-5:-2]
print("Sliced Array with negative indices: ", slice_arr)
#print(nums[::-1])

#4.
#Print every second element of the array starting from the beginning
import array 
arr = array.array('i',[10,20,30,40,50,60,70])
slice_arr = arr[1::2]
print("Every second element:", slice_arr)

#5.
#Given the array [5,10,15,20,25,30]: Slice the first 4 elements and calculate their sum
import array
arr = array.array('i',[5,10,15,20,25,30])
#Slice first 4 elements
slice_arr = arr[:4]
#Calculate sum using a loop
total = 0 
for num in slice_arr:
    total += num
print("Sliced Array:",slice_arr)
print("Sum:", total)

#6.
# Reversed Array
import array
numbers = array.array('i',[1,2,3,4,5])
reversed_arr = numbers[::-1]
print("Reversed Array: ",reversed_arr)