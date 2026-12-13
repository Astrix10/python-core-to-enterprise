"""A context manager that measures a managed operation."""
from contextlib import contextmanager
from time import perf_counter
from collections.abc import Iterator

@contextmanager
def measured(label: str) -> Iterator[None]:
    started = perf_counter()
    try:
        yield
    finally:
        elapsed = perf_counter() - started
        print(f"{label}: {elapsed:.6f}s")

if __name__ == "__main__":
    with measured("calculation"):
        sum(range(100_000))
