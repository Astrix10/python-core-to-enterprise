# Python Runtime Internals — Boundaries and Inspection

The language reference specifies object, execution, import and expression semantics. CPython implements these using concrete object structures, reference counting, cyclic GC and bytecode evaluation. These are not universal guarantees for all Python implementations.

Useful tools: dis for bytecode inspection, gc for garbage collector diagnostics, sys.getsizeof for shallow object size, inspect for runtime metadata and tracemalloc for allocation tracing. Each has limits: getsizeof excludes referents; bytecode is version-dependent; tracemalloc does not equal process RSS.

References: [Data model](https://docs.python.org/3.12/reference/datamodel.html), [Execution model](https://docs.python.org/3.12/reference/executionmodel.html), [dis](https://docs.python.org/3.12/library/dis.html), [gc](https://docs.python.org/3.12/library/gc.html), [tracemalloc](https://docs.python.org/3.12/library/tracemalloc.html).