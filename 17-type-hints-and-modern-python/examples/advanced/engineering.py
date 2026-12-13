"""Use protocols and generic functions for reusable contracts."""
from collections.abc import Iterable
from typing import Protocol, TypeVar

class HasId(Protocol):
    id: int

T = TypeVar("T", bound=HasId)

def index_by_id(items: Iterable[T]) -> dict[int, T]:
    return {item.id: item for item in items}

class User:
    def __init__(self, user_id: int) -> None:
        self.id = user_id

if __name__ == "__main__":
    print(sorted(index_by_id([User(2), User(1)])))
