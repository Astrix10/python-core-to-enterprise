"""Intermediate: decorator that logs a function call."""
from functools import wraps

def announce(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print(f"calling {function.__name__}")
        return function(*args, **kwargs)
    return wrapper

@announce
def add(left: int, right: int) -> int:
    return left + right

if __name__ == "__main__":
    print(add(2, 3))
