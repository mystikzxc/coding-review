'''
Part 2: fill in the blank coding

i chose: number % 2 == 0, because it means that it will only count numbers that are even with no remainder.
'''

def count_even(numbers):
    count = 0

    for number in numbers:
        if number % 2 == 0:
            count += 1

    return count


print(count_even([1, 2, 3, 4, 5, 6]))