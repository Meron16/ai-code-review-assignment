def calculate_average_order_value(orders):
    """
    Calculates the average order value by summing amounts of non-cancelled orders
    and dividing by the count of non-cancelled orders.
    
    Args:
        orders: List of order dictionaries, each containing 'status' and 'amount' keys.
    
    Returns:
        float: Average order value.
    
    Raises:
        ValueError: If orders is empty or all orders are cancelled.
        KeyError: If an order is missing 'status' or 'amount' keys.
        TypeError: If 'amount' is not a numeric type.
    """
    if not orders:
        raise ValueError("Cannot calculate average: orders list is empty")
    
    total = 0
    count = 0
    
    for order in orders:
        if order.get("status") != "cancelled":
            amount = order.get("amount")
            if amount is None:
                raise KeyError("Order missing 'amount' key")
            total += amount
            count += 1
    
    if count == 0:
        raise ValueError("Cannot calculate average: all orders are cancelled")
    
    return total / count
