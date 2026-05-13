'''
Problem 2: Group products by category

Write a function that groups product names by category.
'''

def group_by_category(products):
    categories = {}

    for product in products:
        category = product["category"]

        if category not in categories:
            categories[category] = []
        
        categories[category].append(product["name"])

    return categories

products = [
    {"name": "Laptop", "category": "Tech"},
    {"name": "Mouse", "category": "Tech"},
    {"name": "Shirt", "category": "Fashion"}
]

print(group_by_category(products))