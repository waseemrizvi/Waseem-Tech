from tabulate import tabulate

products = [
    {
        "id": 1001,
        "name": "Wireless Mouse",
        "description": "Wireless mouse with USB receiver",
        "price": 1500,
        "stock": 25,
    }
]


def show_products():
    for product in products:
        del product["description"]
    headers = products[0].keys()
    rows = [product.values() for product in products]
    print(tabulate(rows, headers=headers))
