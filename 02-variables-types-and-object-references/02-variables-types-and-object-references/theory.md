# Chapter 02 — Variables, Types and Object References — Theory

## Topic coverage
Names bind to objects; assignment does not copy. Python is dynamically and strongly typed. Cover int, float, complex, bool, None, str and collection references; mutability, equality vs identity, aliasing, shallow/deep copy, conversions, isinstance and float precision.

## Detailed concepts
Assignment binds names, not storage slots. Shallow copies duplicate an outer container but retain nested references. id() exposes identity during an object's lifetime, not a portable memory address. CPython may cache/intern objects; never rely on that for correctness. bool is a subtype of int. Binary float cannot exactly represent every decimal fraction.

## Runnable illustration
```python
left=[1,2]; right=left; right.append(3); print(left, left is right)
x=[4,5]; y=[4,5]; print(x==y, x is y)
print(int('42'), isinstance(True,int))
```

Expected output:
```text
[1, 2, 3] True\nTrue False\n42 True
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