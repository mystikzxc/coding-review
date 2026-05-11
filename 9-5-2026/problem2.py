'''
Problem 2: Count items above average

Write a function that counts how many numbers are above the average.
'''

def count_above_average(numbers):
    above_average_count = 0

    # get the average of numbers
    average = sum(numbers) / len(numbers)

    for number in numbers:
        if number > average:
            above_average_count += 1

    return above_average_count
        
print(count_above_average([70, 80, 90, 60]))