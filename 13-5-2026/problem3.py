'''
Problem 3: Group tasks by status

Write a function that groups task titles by status.
'''

def group_tasks_by_status(tasks):
    group = {}

    for task in tasks:
        status = task["status"]

        if status not in group:
            group[status] = []
        
        group[status].append(task["title"])

    return group

tasks = [
    {"title": "Fix bug", "status": "To Do"},
    {"title": "Write test", "status": "In Progress"},
    {"title": "Deploy app", "status": "To Do"},
    {"title": "Review code", "status": "Done"}
]

print(group_tasks_by_status(tasks))