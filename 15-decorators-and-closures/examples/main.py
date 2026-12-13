"""Runnable example: Decorators and Closures."""

from functools import wraps
def announce(fn):
 @wraps(fn)
 def wrapper(*a, **k):
  print('Calling', fn.__name__); return fn(*a, **k)
 return wrapper
@announce
def greet(name): return f'Hello {name}'
print(greet('Ada'))
