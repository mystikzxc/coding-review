'''
Problem 2, group scores by pass or fail

Write a function that groups student names into "Pass" or "Fail" based on whether their mark is 50 or above.

Input:
student names and marks

Output:
student names grouped by result

Pattern:

Steps:
create result dictionary with "Pass" and "Fail" list
loop through students
if student mark is more than or equal to 50, append to "Pass" list, else append to "Fail" list
return result
'''

def group_pass_fail(students):
    result = {
        "Pass": [],
        "Fail": []
    }

    for student in students:
        if student["mark"] >= 50:
            result["Pass"].append(student["name"])
        else:
            result["Fail"].append(student["name"])
    
    return result

students = [
    {"name": "Ralp", "mark": 79},
    {"name": "Alex", "mark": 45},
    {"name": "Mia", "mark": 90}
]

print(group_pass_fail(students))