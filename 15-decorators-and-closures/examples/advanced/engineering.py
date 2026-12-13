"""A parameterized decorator that preserves metadata."""
from collections.abc import Callable
from functools import wraps
from time import perf_counter
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

def timed(label: str) -> Callable[[Callable[P, R]], Callable[P, R]]:
    def decorate(function: Callable[P, R]) -> Callable[P, R]:
        @wraps(function)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            started = perf_counter()
            try:
                return function(*args, **kwargs)
            finally:
                elapsed = perf_counter() - started
                print(f"{label}: {elapsed:.6f}s")
        return wrapper
    return decorate

@timed("sum")
def total(values: list[int]) -> int:
    return sum(values)

if __name__ == "__main__":
    print(total([1, 2, 3]))
