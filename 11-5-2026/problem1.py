'''
Problem 1: Remove duplicates

Write a function that removes duplicate items from a list while keeping the original order.
'''

def remove_duplicates(items):
    non_duplicates = []

    for item in items:
        if item not in non_duplicates:
            non_duplicates.append(item)

    return non_duplicates

print(remove_duplicates(["python", "sql", "python", "docker", "sql"]))