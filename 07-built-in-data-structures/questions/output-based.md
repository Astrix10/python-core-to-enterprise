# Output Based
```python
values = [4, 1, 4, 2]
print(sorted(values))
left, right = {1, 2, 3}, {3, 4}
print(left & right, left | right, left - right)
```
Output: `[1, 2, 4, 4]` then `{3} {1, 2, 3, 4} {1, 2}`. Set display order is not a contract to rely on.