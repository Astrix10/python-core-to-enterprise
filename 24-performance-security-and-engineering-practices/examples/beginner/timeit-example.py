"""Beginner: compare a small operation with timeit."""
from timeit import timeit

elapsed = timeit("sum(range(100))", number=10_000)
print(f"{elapsed:.4f}s")
