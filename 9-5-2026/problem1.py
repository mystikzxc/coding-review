'''
Problem 1: Find common items

Write a function that returns items that appear in both lists.
'''

def find_common(list1, list2):
    current_items = []
    commons = []

    for item in list1:
        current_items.append(item)

    for item in list2:
        if item in current_items:
            commons.append(item)

    return commons

print(find_common(["python", "sql", "docker"], ["docker", "aws", "python"]))