# Iterators and Generators — Questions and Worked Answers

## Beginner
1. **Iterable:** an object accepted by iter(), able to provide an iterator.
2. **Iterator:** an object implementing __iter__ and __next__; exhaustion raises StopIteration.
3. **Generator:** a convenient iterator created by a function containing yield or a generator expression.

## Intermediate
4. **Lazy evaluation:** work occurs as values are requested, not all at construction.
5. **One-shot:** a generator maintains progress and is exhausted after completion.
6. **yield vs return:** yield suspends and emits a value; return terminates the generator.
7. **yield from:** delegates iteration to a subiterator and forwards generator protocol behavior.

## Advanced
8. **send/throw/close:** methods for communicating with or terminating a suspended generator.
9. **Resource lifetime:** use try/finally or context managers so early termination does not leak resources.
10. **Materialization:** convert to list only when repeatability/indexing/snapshot behavior justifies memory cost.

## Output-based
A generator expression over range(3) yields 0, 1, 2 on successive next() calls; a fourth call raises StopIteration.

## Worked solution
Use a generator to batch values while retaining only the current batch state. Validate batch size before iteration and yield a final partial batch if present.

## Exercises
Implement a custom iterator; rewrite a list pipeline lazily; use yield from; test early termination and empty input.