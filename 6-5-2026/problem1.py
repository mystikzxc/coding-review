'''
Problem 1: Find the highest number

Write a function that returns the highest number in a list.
'''

numbers = []

def highest_number(numbers):
    highest = 0

    for digit in numbers:
        if digit > highest:
            highest = digit
    
    return highest

print(highest_number([4, 9, 2, 15, 7]))