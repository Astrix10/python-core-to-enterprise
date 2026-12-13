"""Compare eager and lazy transformations."""
from collections.abc import Iterable, Iterator

def positive_squares(values: Iterable[int]) -> Iterator[int]:
    return (value * value for value in values if value > 0)

numbers = [-2, 0, 3, 4]
squares = positive_squares(numbers)
print(next(squares))
print(list(squares))
print(any(value < 0 for value in numbers))
