from decimal import Decimal

print(0.1 + 0.2)
print(Decimal("0.1") + Decimal("0.2"))
try:
    int("12x")
except ValueError as exc:
    print(type(exc).__name__)