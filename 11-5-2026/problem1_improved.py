'''
Problem 1: Remove duplicates

Write a function that removes duplicate items from a list while keeping the original order.
'''

def remove_duplicates(items):
    unique_items = []

    for item in items:
        if item not in unique_items:
            unique_items.append(item)

    return unique_items

print(remove_duplicates(["python", "sql", "python", "docker", "sql"]))