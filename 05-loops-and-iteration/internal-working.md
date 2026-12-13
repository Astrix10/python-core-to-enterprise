# Internal Working — Loops and Iteration

A for statement obtains an iterator by calling `iter()` on the iterable, then requests values with `next()` until `StopIteration`. This is why for loops work with lists, files, generators and custom iterable objects.

`range` represents an arithmetic progression and does not eagerly construct a list. `enumerate` and `zip` produce iterators. `zip` stops at the shortest iterable by default; `strict=True` (Python 3.10+) raises `ValueError` when lengths differ.

A while loop reevaluates its condition before each iteration. Correct loops establish progress toward termination. Mutating a collection while iterating may invalidate assumptions about which elements are visited.

References: [for statement](https://docs.python.org/3/reference/compound_stmts.html#the-for-statement), [iterator types](https://docs.python.org/3/library/stdtypes.html#iterator-types).