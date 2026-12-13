# Iterators and Generators — Advanced Theory

## Iterable and iterator
An iterable can produce an iterator through iter(). An iterator implements __next__ and returns itself from __iter__. Exhaustion is signaled by StopIteration. Iterables may create fresh iterators; an iterator is usually stateful and one-shot.

## Generator functions
A function containing yield produces a generator object when called. Its body runs as iteration advances and suspends at yield, preserving local state. return ends the generator and may provide a StopIteration value internally.

## Generator control
yield from delegates iteration and forwards generator protocol behavior. send can deliver a value to a suspended generator; throw injects an exception; close requests termination. These advanced methods need explicit contracts.

## Lazy pipelines
Generators support streaming and bounded-memory transformations. They defer execution, may expose errors later, and cannot generally be rewound. Materialize when repeat traversal, indexing or snapshot semantics are required.

## Correctness
Handle resource lifetime explicitly; a generator that owns a file should use try/finally or a context manager. Do not assume a generator is automatically closed promptly in every implementation.