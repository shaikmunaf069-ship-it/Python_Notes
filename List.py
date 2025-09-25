#List : A collection of ordered elements.

fruits = ['apple','banana','mango']
print(fruits)

#Adding an Element
fruits.append('orange')
print(fruits)

#Remove an Element from the List
fruits = ['apple','banana','mango','grapes']
fruits.remove('banana')
print(fruits)

#Changing an Element
fruits[1] = 'grapes'
print(fruits)

#Access Elements from a List
fruits = ['apple','banana','mango','grapes','orange']
print(fruits[0])  #Firstfruit
print(fruits[-1]) #Lastfruit

#Sort the List
numbers = [5,7,9,2,1] 
numbers.sort()
print(numbers)


#Check if an Element exists
#Eg.1
fruits = ['apple','mango','stawberry','blue-berry','papaya','orange','banana',
          'grapes','custard-apple','dragon-fruit']
fruit_name = input("ENTER FRUIT NAME : ")

if fruit_name in fruits:
    print("Fruit is present in fruits list.")
else:
    print("Fruit is not there in the list.")

#Eg.2
fruits = ['apple','banana','mango']
if 'grapes' in fruits:
    print("Grapes are in the list")
else:
    print("Grapes are not there in the list")