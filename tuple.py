#Create a tuple of 5 colors and print it.
Colors = ('red','blue','green','yellow','black')
print(Colors)
print(Colors[0])  #First Color
print(Colors[1])  #Last Color

#colors = ('red','green','blue')
#colors[0] = 'pink' #This will raise an error : Type Error


#TUPLE INDEXING
fruits = ('apple','banana','mango','grapes','orange')
print(fruits[0])
print(fruits[2])
print(fruits[-1])
print(fruits[-2])

#Slicing:
#Slicing helps extract multiple elements of one using start:stop:step
#Example
fruits = ('apple','banana','mango','grapes','orange')
#Slice from index 1 to 3 (does not include index 3)
print(fruits[1:3])


#Slice from begginning  upto index 3
print(fruits[:3])

#Slice from index 2 to end 
print(fruits[2:])

#Step slicing:Every second element
print(fruits[::2])

#Reverse Tuple
print(fruits[::-1])

#COUNT METHOD
# .count() ---> count occurances of an element
#Example
numbers = (1,2,3,2,1,2)
count_2 = numbers.count(2)
print(count_2)


#INDEX METHOD
# .index() ---> Find the index of the first occurance of an element
#Example
fruits = ('apple','banana','mango',)
index_apple = fruits.index('apple')
print(index_apple)