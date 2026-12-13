# Internal Working — Built-in Data Structures

Lists are mutable ordered sequences. CPython implements lists using a resizable array of object references, but the language contract is sequence behavior, not a fixed memory layout. Appending is amortized O(1); inserting/removing near the front is O(n).

Tuples are immutable sequences, but immutability is shallow: a tuple may contain mutable objects. A tuple is hashable only when all its elements are hashable.

Sets and dictionaries use hash-based lookup. Average-case membership and lookup are typically O(1), while worst-case behavior can degrade. Keys must be hashable and maintain a stable hash/equality relationship while stored. Dictionary insertion order is a language guarantee from Python 3.7.

`list.sort()` sorts in place and returns None; `sorted()` returns a new list. Sorting is stable.

References: [Built-in types](https://docs.python.org/3/library/stdtypes.html), [Sorting HOWTO](https://docs.python.org/3/howto/sorting.html).