'''
Problem 3: Filter numbers above a target

Write a function that returns only the numbers greater than a target number.
'''

def filter_above(numbers, target):
    result = []

    for number in numbers:
        if number > target:
            result.append(number)

    return result

print(filter_above([3, 8, 12, 5, 20], 10))