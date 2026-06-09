'''
1. Modulo repetition
'''

def group_by_divisible_by_3(numbers):
    result = {
        "Divisible by 3": [],
        "Not divisible by 3": []
    }

    for number in numbers:
        if number % 3 == 0:
            result["Divisible by 3"].append(number)
        else:
            result["Not divisible by 3"].append(number)

    return result

print(group_by_divisible_by_3([1, 2, 3, 4, 5, 6]))