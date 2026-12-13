"""Intermediate: generator expressions and one-pass consumption."""
values = range(1, 8)
odd_squares = (value * value for value in values if value % 2)
print(next(odd_squares))
print(list(odd_squares))
