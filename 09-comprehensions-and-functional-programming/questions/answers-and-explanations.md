# Comprehensions and Functional Programming — Questions and Answers

## Beginner
1. **List vs generator expression:** a list comprehension builds immediately; a generator expression yields lazily.
2. **Dictionary comprehension:** builds key/value pairs; later duplicate keys replace earlier values.
3. **lambda:** creates a small anonymous function containing one expression.

## Intermediate
4. **any/all:** short-circuit at the first result that determines the answer.
5. **map/filter:** return lazy iterators in Python 3 and can be consumed only once.
6. **Generator exhaustion:** each next() advances state; after StopIteration the generator is exhausted.
7. **Comprehension scope:** the iteration variable does not leak into the containing scope in Python 3.

## Advanced
8. **reduce:** folds values into one result; a loop or sum is often clearer for common aggregations.
9. **Purity:** pure functions are easier to test and compose, but I/O and mutation remain useful at system boundaries.
10. **Pipeline design:** keep transformations lazy until a boundary requires materialization.

## Output-based
```python
values = (n * 2 for n in range(3))
print(next(values))
print(list(values))
```
Output: 0 then [2, 4], because the first item was already consumed.

## Worked solution
```python
def total_positive(values):
    return sum(value for value in values if value > 0)
```
The generator expression avoids creating an intermediate filtered list and consumes the iterable once.

## Exercises
Rewrite nested loops as comprehensions; compose pure functions; build a lazy pipeline; test empty and one-shot iterables; compare eager and lazy memory use.