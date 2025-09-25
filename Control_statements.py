#1. the IF statement
"""score = 95
if score > 90:
     print("The IF Statement")
     print("Excellent! You've earned an A.\n")"""

#2. The IF-ELSE Statement
"""num = 17
if num % 2 == 0:
     print("The IF-ELSE Statement")
     print(f"{num} is an even number.\n")
else:
     print("The IF-ELSE Statement")
     print(f"{num} is an odd number.\n")"""

"""age=17
if age > 18:
    print("The IF-ELSE Statement")
    print("You are eligible to vote")"""


#3.The IF-ELIF-ELSE Statement (Chained Statement)
"""score = 35 
if score >90:
    grade = "A"
elif score >80:
    grade = "B"
elif score >70:
    grade = "C"
elif score >60:
    grade = "D"
else:
    grade =  "fail"

print("The IF-ELIF_ELSE Statement")
print(f"A score of {score} gets a grade of {grade}.") #f string or formatted string
print(f"A score of "+str(score)+" gets a grade of "+grade+".\n")"""


#4.  Nested IF-ELSE STatement
"""num = 78
if num >0:
    if num >25:
        if num >50:
            if num >75:
                print("The Nested IF-ELSE Statement")
                print(f"{num} is greater than 75.\n")
            else:
                print("The Nested IF-ELSE Statement")
                print(f"{num} is not greater than 75.\n")
        else:
            print("The Nested IF-ELSE Statement")
            print(f"{num} is not greater than 50.\n")
    else:
        print("The Nested IF-ELSE Statement")
        print(f"{num} is not greater than 25.\n")
else:
    print("The Nested IF-ELSE Statement")
    print(f"{num} is not greater than 0.\n")"""

"""marks =int(input("Enter your Marks: "))
if marks >90:
    grade = "A"
elif marks >80:
    grade = "B"    
elif marks >70:
    grade = "C"
elif marks >60:
    grade = "D"
else:
    grade = "F"

print("The IF-ELIF-ELSE Statement")
print(f"A marks of {marks} gets a grade of {grade}.\n")"""


## Even and Positive
num = int(input("Enter a number: "))