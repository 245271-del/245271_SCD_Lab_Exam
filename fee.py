RATES: dict[str, int] = {
    "Standard": 100,
    "priority": 150,
    "express": 200,
}


def calculate_fee(kind: str, quantity: int) -> int:
    if quantity < 1:
        raise ValueError(f"Quantity must be at least 1, got {quantity}.")

    try:
        rate = RATES[kind]
    except KeyError as exc:
        raise ValueError(f"Unknown parcel kind: {kind!r}.") from exc

    return quantity * rate
