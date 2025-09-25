#Creating Numpy array
import numpy as np
#1D array
arr1 = np.array([1,2,3,4,5])
print(arr1)                
#2D array
arr2 = np.array([[1,2,3],[4,5,6]])      
print(arr2)

#Example :Addition of two arrays
#Using python arrays (with looping)
import array
a = array.array('i',[1,2,3])
b = array.array('i',[4,5,6])
result = array.array('i',[a[i]+b[i] for i in range(len(a))])
print(result)

#Using numpy array(vectorized operation)
import numpy as np
a = np.array([1,2,3])    
b = np.array([4,5,6])
result = a + b
print(result)


#Methods and Operations in Numpy Arrays
#A. Bassic array information
import numpy as np
arr = np.array([1,2,3,4,5])
print(arr.ndim)          #Returns the number of dimensions(axes) of the array
print(arr.shape)         #Returns a tuple showing the size of the array in each dimension(rows, columns, etc.)
print(arr.size)          #Returns the total number of elements in the array
print(arr.dtype)         #Returns the data type of the elements in the array
print(arr.itemsize)      #Returns the size (in bytes) of each element in the array
print(arr.nbytes)        #Returns the total number of bytes consumed by the elements of the
                        #array (size * itemsize)    
print(type(arr))         #Returns the type of the array object


#B. Creating arrays with Numpy
import numpy as np
print(np.zeros(5))          #Creates an array of 5 zeros zeros--> [0. 0. 0. 0. 0.]
print(np.ones(5))           #Creates an array of 5 ones ones--> [1. 1. 1. 1. 1.]
print(np.arange(1,10,2))  #Creates an array with a range of values from 1 to 9 with a step of 2--> [1 3 5 7 9]

#C. Indexing and Slicing
import numpy as np
arr = np.array([10,20,30,40,50])
print(arr[0])           #First element of the array--> 10
print(arr[-1])          #Last element of the array--> 50
print(arr[1:4])         #Elements from index 1 to 3--> [20 30 40]
print(arr[:3])          #First three elements--> [10 20 30]
print(arr[2:])          #Elements from index 2 to the end--> [30 40 50]