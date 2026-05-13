'''
Problem 1: Find the most expensive product

Write a function that returns the name of the most expensive product.
'''

def most_expensive_product(products):
    most_expensive = products[0]

    for product in products:
        if product["price"] > most_expensive["price"]:
            most_expensive = product
    
    return most_expensive["name"]

products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 40},
    {"name": "Monitor", "price": 300}
]

print(most_expensive_product(products))