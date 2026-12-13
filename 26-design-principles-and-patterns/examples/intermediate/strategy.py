"""Intermediate: inject interchangeable behavior."""
from collections.abc import Callable

def apply_discount(price: int, policy: Callable[[int], int]) -> int:
    if price < 0:
        raise ValueError("price must be non-negative")
    return policy(price)

def no_discount(price: int) -> int:
    return price

def half_off(price: int) -> int:
    return price // 2

if __name__ == "__main__":
    print(apply_discount(100, half_off))
