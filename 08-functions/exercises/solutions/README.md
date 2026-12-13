# Functions — Worked Solution Guide

## Safe accumulator
```python
def append_value(value: int, values: list[int] | None = None) -> list[int]:
    result = [] if values is None else values.copy()
    result.append(value)
    return result
```
This avoids shared default state and returns a new outer list.

## Closure counter
Store the current value in the enclosing scope and update it with nonlocal. Expose separate next/reset callables or return a small stateful object if the interface grows.

## Decorator
Use ParamSpec and TypeVar to model the wrapped callable's parameters and result; use functools.wraps for metadata. Test positional args, keyword args, exceptions and introspection.

## Iterative traversal
Use a list as an explicit stack. Push children in reverse order when preserving left-to-right traversal. Test empty trees and deeply nested structures.