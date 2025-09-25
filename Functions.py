#Functions:
#A function is a block of code that is used to perform a specific task.
#Syntax:
def function_name():
    #Code block
    print("Hello,World!")

#Example:
def greet():
    print("Welcome to Python Functions!")
greet()


#Passing parameters and arguments:
#Example:
def greet_user(name):
    print("Hello, ",name)
#Calling the function with an argument
greet_user("Munaf")



#Function Arguments Types:
#1. Positional Arguments
#Example:
def add(a,b):
    print("Sum is: ",a+b)
add(5,10) 

#2. Keyword Arguments
#Example:
def introduce(name,age):
    print(f"My name is {name} and I am {age} years old.")
introduce(age=19,name="Munaf")

#3. Default Arguments
#Example:
def greet(name="Guest"):
    print(f"Hello",name)
greet()
greet("Munaf")

#Scope of Variables:
#Example of local vs global variable
x = 100 #Global variable
def func():
    y = 50 #Local variable
    print("Inside function x=",x) #Access global
    print("Outside function y=",y) #Access local
func()