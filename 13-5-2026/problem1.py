'''
Problem 1: Group students by grade

Write a function that groups student names by grade.
'''

def group_by_grade(students):
    grouped = {}

    for student in students:
        grade = student["grade"]

        if grade not in grouped:
            grouped[grade] = []

        grouped[grade].append(student["name"])

    return grouped

students = [
    {"name": "Ralp", "grade": "HD"},
    {"name": "Alex", "grade": "C"},
    {"name": "Mia", "grade": "HD"},
    {"name": "Jay", "grade": "D"}
]

print(group_by_grade(students))