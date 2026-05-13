'''
Problem 3: Debug this code

This code is supposed to return the total sales amount.

Fix it.
'''

def total_sales(orders):
    total = 0

    for order in orders:
        total += order["amount"]

    return total

orders = [
    {"order_id": 1, "amount": 50},
    {"order_id": 2, "amount": 75},
    {"order_id": 3, "amount": 25}
]

print(total_sales(orders))