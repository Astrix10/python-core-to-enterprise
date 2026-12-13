"""Runnable example: Python Interview Preparation."""

def counter():
    value = 0
    def increment():
        nonlocal value
        value += 1
        return value
    return increment
c = counter()
print(c(), c(), c())
