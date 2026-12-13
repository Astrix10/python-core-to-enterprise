"""A compact interview exercise: stable deduplication."""
from collections.abc import Iterable
from typing import TypeVar

T = TypeVar("T")

def unique_in_order(values: Iterable[T]) -> list[T]:
    seen: set[T] = set()
    result: list[T] = []
    for value in values:
        if value not in seen:
            seen.add(value)
            result.append(value)
    return result

if __name__ == "__main__":
    print(unique_in_order([3, 1, 3, 2, 1]))
