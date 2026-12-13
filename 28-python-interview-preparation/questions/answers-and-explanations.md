# Python Interview — Questions and Worked Answers

## Core language
1. **Pass semantics:** Python evaluates arguments and binds resulting objects to parameters; mutation of shared mutable objects is visible, rebinding a parameter is local.
2. **Identity vs equality:** is tests object identity; == tests value equality.
3. **Mutable default:** evaluated once at definition time; use None sentinel or immutable default.
4. **LEGB:** local, enclosing, global, built-in name lookup.
5. **Generator:** iterator whose execution suspends at yield.
6. **Decorator:** callable transformation applied at definition time.
7. **Descriptor:** object participating in attribute access through special methods.
8. **MRO:** class lookup order in multiple inheritance.

## Runtime and engineering
9. **GIL:** CPython runtime detail; traditional builds serialize Python bytecode execution within one process, but do not imply thread safety.
10. **Asyncio:** cooperative task scheduling; blocking calls stall the event loop.
11. **Typing:** annotations support tools but are not automatic runtime enforcement.
12. **Pickle:** never load untrusted pickle data.
13. **Testing:** coverage does not prove assertions are meaningful.
14. **Profiling:** optimize measured bottlenecks with representative workloads.

## Worked problem-solving answer
For stable deduplication, maintain a set for membership and a list for output order. Average time is O(n) under expected hash behavior; auxiliary space is O(n). This implementation requires hashable values; for unhashable values, use a different equality-based strategy with potentially O(n²) cost.

## Practice
Solve one problem each for arrays, strings, hash maps, stacks, queues, trees, graphs, recursion and dynamic programming. For each, state invariant, complexity and edge cases.