#Break : used to stop the loop completely when a condition is met.

#Example 1:
for number in range(1,10):
    if number == 5:
        print("Breaking the loop at number 5")
        break
print("Number:",number)

#Example 2:Find the first number divisible by 13 
for number in range(1,100):
    if number % 13 == 0:
        print(f"found it! the first number is divisible is 13 is {number}. ")
        break

#Example 3: Write a program that should not end upto you enter 'exit' ?
while True:
    user_input = input("Enter 'exit' to stop: ")
    if user_input == 'exit':
        print("Exiting loop...")
        break
    print("You entered:",user_input) 