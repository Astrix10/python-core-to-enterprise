"""Runnable example for Built-in Data Structures."""

items = ['pear', 'apple', 'pear']
counts = {}
for item in items:
    counts[item] = counts.get(item, 0) + 1
print(sorted(set(items)), counts)
