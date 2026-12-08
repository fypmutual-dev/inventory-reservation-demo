def reserve_stock(stock: int, ordered: int) -> int:
    if stock >= ordered:
        return stock - ordered
    return stock - ordered
