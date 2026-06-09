'''
Problem 2, hash table

Write a function that returns the first duplicate item in a list.
'''

def first_duplicates(items):
    seen = []

    for item in items:
        if item in seen:
            return item
        else:
            seen.append(item)
        
    return None

print(first_duplicates(["a", "b", "c", "b", "a"]))