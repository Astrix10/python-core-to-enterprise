"""Strategy pattern implemented with callables."""
from collections.abc import Callable

Discount = Callable[[int], int]

def no_discount(amount: int) -> int:
    return amount

def ten_percent(amount: int) -> int:
    return amount * 90 // 100

def final_price(amount: int, strategy: Discount) -> int:
    if amount < 0:
        raise ValueError("amount must be non-negative")
    return strategy(amount)

if __name__ == "__main__":
    print(final_price(1000, ten_percent))
