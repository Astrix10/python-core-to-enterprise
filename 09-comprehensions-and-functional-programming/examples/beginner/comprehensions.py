"""Beginner: list, set, and dictionary comprehensions."""
numbers = [1, 2, 2, 3, 4]
squares = [number * number for number in numbers]
unique = {number for number in numbers}
labels = {number: f"item-{number}" for number in unique}
print(squares)
print(sorted(unique))
print(labels)
