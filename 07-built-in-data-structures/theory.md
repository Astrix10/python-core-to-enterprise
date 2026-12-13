# Chapter 07 — Built-in Data Structures

## Lists and tuples
Lists are mutable ordered sequences. Tuples are immutable ordered sequences and support packing/unpacking. Tuple immutability is shallow: a tuple may contain mutable members.

## Sets
Sets store unique hashable elements and support union, intersection, difference and symmetric difference. They are useful for uniqueness and membership checks.

## Dictionaries
Dictionaries map hashable keys to values. Insertion order is guaranteed from Python 3.7. get, setdefault, update, pop, items, keys and values are common APIs.

## Comprehensions
List, set and dictionary comprehensions create collections from iterables. Keep them readable; use a normal loop for complex control flow.

## Hashability and complexity
Hashable objects must maintain stable hash/equality behavior while used as keys. Average set/dict lookup is typically O(1), though worst-case behavior can degrade. List membership is O(n).

## Sorting
sorted returns a new list; list.sort mutates in place and returns None. Sorting is stable.

## Example
```python
values = [4, 1, 4, 2]
print(sorted(values))
print(set(values))
```
Output: `[1, 2, 4, 4]`; the set contains `{1, 2, 4}` (display order is not guaranteed).

Further reading: [Built-in types](https://docs.python.org/3/library/stdtypes.html), [Sorting HOWTO](https://docs.python.org/3/howto/sorting.html).