# Exercise Solutions — Operators and Expressions

A port validator can use a clear chained comparison:

```python
def is_valid_port(value: int) -> bool:
    return 1 <= value <= 65535
```

A bit mask can set a flag with `mask | flag`, clear it with `mask & ~flag`, and test it with `bool(mask & flag)`.

For a Vector class, define the supported operand contract. In `__add__`, check the operand type and return NotImplemented for unsupported types. Construct a new Vector rather than mutating either operand. Equality should compare both coordinates and return NotImplemented or NotImplemented-compatible behavior for unsupported comparisons.

For boolean refactoring, name intermediate conditions or use early returns. Tests should include boundaries and cases where a short-circuited expression would otherwise call a side-effecting function.