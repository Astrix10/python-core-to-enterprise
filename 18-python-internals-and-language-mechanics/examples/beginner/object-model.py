"""Beginner: inspect identity, type, and representation."""
value = [1, 2, 3]
alias = value
print(type(value).__name__)
print(value is alias)
print(repr(value))
