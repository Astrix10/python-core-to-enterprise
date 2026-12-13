# Chapter 03 — Operators and Expressions — Theory

## Topic coverage
Expression evaluation; arithmetic, floor division and modulo; comparisons and chaining; boolean short-circuit; bitwise operations; membership and identity; precedence, associativity and operator overloading.

## Detailed concepts
Expression evaluation follows language-defined precedence and associativity. and/or short-circuit and return one operand, not necessarily bool. Rich comparisons can dispatch to special methods. Bitwise operators are distinct from boolean operators. Avoid hiding side effects in complex expressions.

## Runnable illustration
```python
print(7/2, 7//2, -7//2, 7%2)
print(1<3<5)
print('' or 'fallback', 0 and 10)
print(5&3, 5|3, 5^3)
print(2 in [1,2], None is None)
```

Expected output:
```text
3.5 3 -4 1\nTrue\nfallback 0\n1 7 6\nTrue True
```

## Best practices
- Prefer explicit, readable code over clever expressions.
- Validate external input and handle expected errors at boundaries.
- Add tests for empty, typical and boundary inputs.
- Use type hints where they clarify contracts.
- Do not rely on CPython implementation details for correctness.

## Common misconceptions
- A name is not a typed box containing a value.
- Assignment is not a copy operation.
- Similar-looking output does not imply object identity.
- Runtime behavior and performance details can vary by implementation and version.