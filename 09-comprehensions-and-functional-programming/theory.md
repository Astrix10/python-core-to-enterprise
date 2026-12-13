# Comprehensions and Functional Programming — Advanced Theory

## Comprehensions
List, set and dictionary comprehensions construct collections from iterables with optional filters and nested clauses. Keep them simple; move multi-step transformations into named functions.

## Laziness
Generator expressions produce values on demand. They reduce intermediate allocations but are usually one-shot iterators; exceptions and side effects may occur during iteration rather than construction. Materialize at boundaries when indexing, repeated traversal or stable snapshots are required.

## Functional tools
map transforms, filter selects, any/all short-circuit, and functools.reduce folds an iterable. Prefer a comprehension or built-in when it communicates intent more clearly. Use reduce only when a fold is genuinely clearer.

## Functions as values and purity
Higher-order functions accept or return callables. lambda is limited to one expression and suits small local callbacks. A pure function has no observable side effects and returns the same result for the same inputs; Python does not enforce purity.

## Trade-offs
Lazy pipelines save memory but defer work and errors. Eager collections use more memory but are repeatable and inspectable. Measure representative workloads.