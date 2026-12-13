"""Runnable example: Performance Security and Engineering Practices."""

from timeit import timeit
values = list(range(10000))
print(timeit('sum(values)', globals=globals(), number=100))
