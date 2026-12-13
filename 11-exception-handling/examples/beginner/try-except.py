"""Beginner: handle a specific conversion failure."""
raw = "42"
try:
    value = int(raw)
except ValueError:
    print("not an integer")
else:
    print(value)
