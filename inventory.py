def reserve_stock(stock: int, ordered: int) -> int:
    if stock >= ordered:
        return stock - ordered
    # Preserve stock when the order cannot be fulfilled.
    return stock
