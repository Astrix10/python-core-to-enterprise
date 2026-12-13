# Comprehensions and Functional Programming — Worked Solution Guide

## Lazy positive total
```python
def total_positive(values):
    return sum(value for value in values if value > 0)
```
The generator expression avoids a separate filtered list and sum consumes the input once.

## Composition
For unary functions f and g, composition returns a function that computes f(g(value)). State the order explicitly and test with non-commutative transformations.

## Single-pass rule
Do not inspect a generator and then attempt to iterate it again. If repeatability is required, materialize once and document the memory cost.

## Benchmarking
Use representative data and tracemalloc for Python allocation comparisons. Ensure both implementations produce the same result before comparing performance.