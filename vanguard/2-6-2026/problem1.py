'''
Problem 1, count numbers above target

Write a function that counts how many numbers are greater than a target.

Input: 
list of numbers and target

Output: 
count of numbers greater than target

Pattern: 
loop condition plus

Steps:
set count to 0
loop through numbers
if number is greater than target, add 1
return count
'''

def count_above_target(numbers, target):
    count = 0

    for number in numbers:
        if number > target:
            count += 1
    return count

print(count_above_target([3, 8, 12, 5, 20], 10))