'''
Problem 3, debug this code

This code should return the total number of passed students.
'''

def count_passed(students):
    total = 0

    for student in students:
        if student["mark"] >= 50:
            total += 1

    return total


students = [
    {"name": "Ralp", "mark": 78},
    {"name": "Alex", "mark": 45},
    {"name": "Mia", "mark": 90}
]

print(count_passed(students))