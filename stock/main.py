# Product data: (Product ID, Price, Stock Quantity)
products: list[tuple[str, float | str, int]] = [ # notice the type hinted variables
    ("p001", 150.00, 5),
    ("p002", 200.00, 0),
    ("p003", 50.50, 10),
    ("p004", "99.99", 3),   # input is a string, not a float
    ("p005", 300.00, 0),
    ("p006", 75.00, -1),    # how would you handle this?
]

"""
Problem Statement:

    Processing a list of products and calculate stock information.

    Input:
        product_list: List of tuples in format (product_id, price, quantity).

    Returns:
        total_value (float): Total value of all products in stock.
        out_of_stock_items (list[str]): List of product IDs with zero or invalid stock.
"""
def process_stock(product_list: list[tuple[str, float | str, int]]) -> tuple[float, list[str]]:
    # Used python type hints to specify the expected types of inputs and outputs
    total_value: float = 0.0
    out_of_stock_items: list[str] = []

    for product in product_list:
        try:
            price = float(product[1]) # Converting price to float if it's a string
        except (ValueError, TypeError):
            price = 0.0
            
        if product[2] < 0: # Handling negative stock quantities
            quantity = 0
        else:
            quantity = product[2]
            
        # Calculate the value of each product in stock
        stock_value = price * quantity
        total_value += stock_value # Adding total stock value not assigning it

        # Check for out of stock items using quantity variable
        if quantity == 0:
            out_of_stock_items.append(product[0]) # Append product ID to out_of_stock_items

    return total_value, out_of_stock_items


stock_value, low_stock = process_stock(products)

# Display results
if __name__ == "__main__":
    stock_value, low_stock = process_stock(products)
    print(f"Total value of all stock: {stock_value}")
    print(f"Out of stock products: {low_stock}")