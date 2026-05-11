'''
Problem 3: Debug this code

This code is supposed to return the total price of items in a cart, but it has bugs.

Fix it.
'''

def total_cart(cart):
    total = 0

    for item in cart:
        total += item["price"]

    return total

cart = [
    {"name": "book", "price": 20},
    {"name": "pen", "price": 5},
    {"name": "bag", "price": 50}
]

print(total_cart(cart))