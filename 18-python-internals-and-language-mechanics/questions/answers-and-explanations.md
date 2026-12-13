# Internals and Language Mechanics — Questions and Worked Answers

## Beginner
1. **Object model:** every object has identity, type and value.
2. **Special methods:** implement protocols such as iteration, arithmetic and context management.
3. **Namespace:** mapping from names to objects.

## Intermediate
4. **Descriptor:** defines attribute access through __get__/__set__/__delete__.
5. **MRO:** determines class attribute/method lookup order.
6. **super():** follows MRO rather than selecting a hard-coded parent.
7. **GC:** supplements object lifetime management by finding unreachable cycles in CPython.

## Advanced
8. **Reference counting:** CPython implementation detail, not a cross-implementation language guarantee.
9. **Bytecode:** implementation/version-specific; do not build application correctness on opcode sequences.
10. **sys.getsizeof:** reports shallow size, not the complete transitive memory footprint.
11. **Finalization:** do not rely on immediate __del__ execution for resource cleanup.

## Output-based
dis.dis output may differ across Python versions; the stable behavior is the function's returned value, not a fixed opcode listing.

## Worked solution
Use context managers for file/lock lifetimes; use tracemalloc for Python allocation investigations; interpret sys.getsizeof as shallow size only; use dis for learning and diagnostics rather than compatibility logic.

## Exercises
Inspect MRO; implement a descriptor; compare property lookup; inspect a generator; measure allocations and document tool limitations.