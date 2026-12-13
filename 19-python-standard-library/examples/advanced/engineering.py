"""Use standard-library tools for counting, grouping, and duration timing."""
from collections import Counter, defaultdict
from itertools import islice
from time import monotonic

words = ["python", "core", "python", "advanced"]
print(Counter(words).most_common(2))

groups: dict[int, list[str]] = defaultdict(list)
for word in words:
    groups[len(word)].append(word)
print(dict(groups))

started = monotonic()
first_three = list(islice(range(100), 3))
print(first_three, monotonic() >= started)
