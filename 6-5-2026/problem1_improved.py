'''
Problem 1: Find the highest number

Write a function that returns the highest number in a list.
'''

def highest_number(numbers):

    # set first item in the list as highest
    highest = numbers[0]

    for number in numbers:
        if number > highest:
            highest = number
    
    return highest

print(highest_number([4, 9, 2, 15, 7]))