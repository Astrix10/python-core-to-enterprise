"""Demonstrate composition, dataclasses, and invariant validation."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Money:
    cents: int
    currency: str = "USD"

    def __post_init__(self) -> None:
        if self.cents < 0:
            raise ValueError("cents cannot be negative")
        if len(self.currency) != 3 or not self.currency.isalpha():
            raise ValueError("currency must be a three-letter code")

@dataclass
class Cart:
    total: Money

    def add(self, amount: Money) -> None:
        if amount.currency != self.total.currency:
            raise ValueError("currency mismatch")
        self.total = Money(self.total.cents + amount.cents, self.total.currency)

if __name__ == "__main__":
    cart = Cart(Money(500))
    cart.add(Money(250))
    print(cart.total)
