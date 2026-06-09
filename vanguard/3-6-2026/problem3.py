'''
Part 3, list and dictionary practice

Input:
a list of numbers

Output:
a dictionary of "Even" and "Odd lists

Steps:
create a group dictionary containing "Even" and "Odd" lists
loop through numbers list
if number % 2 == 0, append to "Even" list, else append to "Odd" list
return group
'''

def group_even_odd(numbers):
    group = {
        "Even": [],
        "Odd": []
    }

    for number in numbers:
        if number % 2 == 0:
            group["Even"].append(number)
        else:
            group["Odd"].append(number)

    return group

print(group_even_odd([1, 2, 3, 4, 5, 6]))