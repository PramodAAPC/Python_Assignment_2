"""
Task 2: Sum of Integers from 1 to 50 Using a Loop

Problem Statement: Write a Python program that:
1.   Uses a for loop to iterate over numbers from 1 to 50.
2.   Calculates the sum of all integers in this range.
3.   Displays the final sum.

Expected Output:
The program should return:
The sum of numbers from 1 to 50 is: 1275
"""

#Method1
number = []
for i in range(1,51):
 number.append(i)
print(number)
print("The sum of numbers from 1 to 50 is:",sum(number))

#Method2
total = 0
for i in range(1,51):
    total += i

print(f"The sum of numbers from 1 to 50 is: {total}")