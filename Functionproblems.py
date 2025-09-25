#1.Write a function mul_numbers(a,b) that returns the mul of  a and b.
def multiply_numbers(a, b):
    print("Multiplication is: ", a * b)
multiply_numbers(5, 10)


#2.The function should if the number is even or odd and print the result.
def check_even_odd(num):
    if num % 2 == 0:
        print(num, "is Even")
    else:
        print(num, "is Odd")
check_even_odd(7)
check_even_odd(12)
check_even_odd(0)

#3.The function should return the factorial of a n
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
print("Factorial is: ", factorial(5))
print("Factorial is: ", factorial(0))

#4.Write a function largest_of_three(a,b,c).
def largest_of_three(a, b, c):
    if a > b and a > c:
        return a
    elif b > c:
        return b
    else:
        return c
print("Largest is: ", largest_of_three(10, 20, 15))
#5.Reverse_string(s)
def reverse_string(s):
    return s[::-1]
print("Reversed string is: ", reverse_string("123456789"))


#6.The function should return the number of vowels(a,e,i,o,u) in a string passed
word =input("Enter a sentence: ")
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:                  
        if char in vowels:
            count += 1
    return count
print("Number of vowels: ", count_vowels(word))          

#7. the function should return the number of consonants in a string passed
def count_consonants(s):        
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
        if char.isalpha() and char not in vowels:
            count += 1
    return count
print("Number of consonants: ", count_consonants(word))
