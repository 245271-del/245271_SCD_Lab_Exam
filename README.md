cat << 'EOF' > README.md
# Delivery Service Fee Calculator

This project provides a parcel delivery fee calculator in `fee.py` using a rate mapping and type hints.

## `calculate_fee(kind: str, quantity: int) -> int`

Calculates the total delivery fee based on parcel type and quantity:
- `"Standard"`: Rs 100 per parcel
- `"priority"`: Rs 150 per parcel
- `"express"`: Rs 200 per parcel

Raises a `ValueError` if `quantity` is less than `1` or if `kind` is not a recognized parcel type.