# Chapter 02 — Variables, Types and Object References — Exercise Solutions

## Suggested approach
- Start by stating assumptions and expected behavior.
- Choose the simplest built-in feature that satisfies the requirements.
- Handle invalid and boundary inputs explicitly.
- Add tests before optimizing.
- Explain why the solution is correct and identify trade-offs.

## Reference solution pattern
```python
left=[1,2]; right=left; right.append(3); print(left, left is right)
x=[4,5]; y=[4,5]; print(x==y, x is y)
print(int('42'), isinstance(True,int))
```

The example demonstrates the chapter's core semantics. For the independent and challenge exercises, preserve the same discipline: separate input validation, core logic and output; test empty and boundary cases; avoid undocumented implementation assumptions.

## Self-review
- Does the solution meet every stated requirement?
- Are error cases explicit?
- Is the code readable without comments explaining every line?
- Are tests deterministic?