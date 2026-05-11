'''
Problem 1: Find common items

Write a function that returns items that appear in both lists.
'''

def find_common(list1, list2):
    commons = []

    for item in list1:
        if item in list2:
            commons.append(item)

    return commons

print(find_common(["python", "sql", "docker"], ["docker", "aws", "python"]))