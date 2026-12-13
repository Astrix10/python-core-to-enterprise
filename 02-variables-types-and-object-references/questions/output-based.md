# Output-Based — Variables, Types and Object References

Predict each result before running.

```python
a = [1, 2]
b = a
b += [3]
print(a, a is b)

x = [[1], [2]]
y = x.copy()
y[0].append(9)
print(x)

p = [4]
q = [4]
print(p == q, p is q)
print(isinstance(False, int))
```

Write the exact output and explain each identity and mutation step.