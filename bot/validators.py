def validate_order_input(order_type: str, price: float = None):
    """Validates that a LIMIT order has a price attached."""
    if order_type.upper() == "LIMIT" and (price is None or price <= 0):
        raise ValueError("A valid Price is required for LIMIT orders.")
    if order_type.upper() == "MARKET" and price is not None:
        raise ValueError("MARKET orders do not require a price.")
    return True