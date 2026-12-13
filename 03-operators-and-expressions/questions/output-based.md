# Output-Based — Operators and Expressions

Predict output and justify each evaluation.

```python
print(7 / 2, 7 // 2, -7 // 2, 7 % 2)
calls = []
def mark(value):
    calls.append(value)
    return value
print(mark(0) and mark(1))
print(mark(2) or mark(3))
print(calls)
print(1 < 2 < 3, 3 < 2 < 1)
```

Expected reasoning must include which function calls are skipped by short-circuiting.