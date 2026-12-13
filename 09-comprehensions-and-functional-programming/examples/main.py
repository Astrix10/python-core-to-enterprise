"""Runnable example for Comprehensions and Functional Programming."""

values = [1, 2, 3, 4, 5]
squares = [n*n for n in values if n % 2]
print(squares)
print(any(n > 4 for n in values))
