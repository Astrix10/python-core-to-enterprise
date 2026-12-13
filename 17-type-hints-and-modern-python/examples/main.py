"""Runnable example: Type Hints and Modern Python."""

def first_or_none[T](items: list[T]) -> T | None:
    return items[0] if items else None
print(first_or_none(['a','b']))
