'''
Problem 2: Count passed marks

Write a function that counts how many marks are 50 or above.
'''

def count_passed(marks):
    count = 0

    for mark in marks:
        if mark >= 50:
            count += 1
            
    return count

print(count_passed([45, 70, 82, 49, 50]))