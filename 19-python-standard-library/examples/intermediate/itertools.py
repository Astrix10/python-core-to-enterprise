"""Intermediate: lazily combine and consume iterables."""
from itertools import chain, islice

values = chain([1, 2], [3, 4, 5])
print(list(islice(values, 4)))
