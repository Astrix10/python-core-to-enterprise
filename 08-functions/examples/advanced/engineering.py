"""Demonstrate parameter kinds, safe defaults, and closure state."""
from collections.abc import Callable

def build_counter(*, start: int = 0) -> Callable[[], int]:
    value = start
    def next_value() -> int:
        nonlocal value
        value += 1
        return value
    return next_value

def render(name: str, /, *, upper: bool = False) -> str:
    result = f"Hello, {name}"
    return result.upper() if upper else result

counter = build_counter(start=4)
print(counter(), counter())
print(render("Ada", upper=True))
