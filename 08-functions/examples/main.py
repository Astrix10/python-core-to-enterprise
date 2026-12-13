"""Runnable example for Functions."""

def total(*values: int, tax: float = 0.0) -> float:
    return sum(values) * (1 + tax)
print(total(10, 20, tax=0.1))
