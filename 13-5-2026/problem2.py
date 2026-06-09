'''
Problem 2: Group orders by customer

Write a function that groups order amounts by customer.
'''

def group_orders_by_customer(orders):
    grouped = {}

    for order in orders:
        customer = order["customer"]

        if customer not in grouped:
            grouped[customer] = []
        
        grouped[customer].append(order["amount"])
    
    return grouped
        
orders = [
    {"customer": "Sarah", "amount": 50},
    {"customer": "John", "amount": 30},
    {"customer": "Sarah", "amount": 70},
    {"customer": "Mia", "amount": 25}
]

print(group_orders_by_customer(orders))