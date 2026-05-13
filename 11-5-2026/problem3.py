'''
Problem 3: Debug this code

This code is supposed to return the names of students who passed.

Fix it.
'''

def passed_students(students):
    passed = []

    for student in students:
        if student["mark"] >= 50:
            passed.append(student["name"])

    return passed

students = [
    {"name": "Ralp", "mark": 78},
    {"name": "Alex", "mark": 45},
    {"name": "Mia", "mark": 90}
]

print(passed_students(students))