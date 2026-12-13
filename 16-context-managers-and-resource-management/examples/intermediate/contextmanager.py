"""Intermediate: create a context manager with contextlib."""
from contextlib import contextmanager
from collections.abc import Iterator

@contextmanager
def managed(label: str) -> Iterator[str]:
    print("enter", label)
    try:
        yield label.upper()
    finally:
        print("exit", label)

if __name__ == "__main__":
    with managed("resource") as value:
        print(value)
