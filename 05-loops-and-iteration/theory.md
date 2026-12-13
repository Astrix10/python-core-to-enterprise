# Chapter 05 — Loops and Iteration

## for and iterables
A for loop works with any iterable, not only numeric ranges. It obtains an iterator and requests values until StopIteration. Prefer direct iteration when an index is not needed.

## while and termination
while reevaluates a condition before each iteration. Ensure each path makes progress toward termination. State a loop invariant when the algorithm is non-trivial.

## range, enumerate and zip
range represents an arithmetic progression and does not eagerly build a list. enumerate pairs values with indices. zip combines corresponding values and stops at the shortest input by default; strict=True (Python 3.10+) raises ValueError for unequal lengths.

## Loop control and complexity
break exits; continue skips the remainder of the current iteration. Loop else executes only without break. Nested loops over n and m items often perform O(n*m) work.

## Mutation during iteration
Avoid changing the size/order of a collection while traversing it. Build a new collection, iterate over a copy, or use a deliberate index strategy.

## Example
```python
names = ["Ada", "Grace"]
for index, name in enumerate(names, start=1):
    print(index, name)
```
Output: `1 Ada` and `2 Grace`.

Further reading: [for statement](https://docs.python.org/3/reference/compound_stmts.html#the-for-statement), [iterator types](https://docs.python.org/3/library/stdtypes.html#iterator-types).