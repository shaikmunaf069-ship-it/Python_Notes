#CONTINUE :
# Used to skip the current iteration and continue with the next one

#Example.1 Skipping the number
"""for number in range(1,6):
   if number == 3:
     print("Skipping number 3")
     continue
   print("Number:",number)"""

#Example.2 Skip negative numbers
"""List = [1,-2,3,-4,5,-6]
for num in List:
   if num<0:
      continue
   print(num)"""

#Example.3 Skip multiples of 3
List = [3,4,9,14,15,20,24,25]
for number in List:
   if number%3 == 0:
      continue
   print(number)
   
     #OR

#Example.3 Skip the multiples of 3
for i in range(1,11):
     if i % 3 == 0:
       continue
     print(i)