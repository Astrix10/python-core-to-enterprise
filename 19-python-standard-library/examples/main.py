"""Runnable example: Python Standard Library."""

from collections import Counter
from itertools import islice, count
print(Counter('mississippi').most_common(2))
print(list(islice(count(10,2),4)))
