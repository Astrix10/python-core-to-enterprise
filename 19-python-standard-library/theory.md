# Python Standard Library — Advanced Theory

## Standard-library selection
The standard library supplies portable building blocks for common tasks. Prefer a well-maintained standard module over custom low-level code when its semantics fit. Check platform availability and version notes before depending on specialized modules.

## Core families
collections provides specialized containers such as deque, Counter, defaultdict and ChainMap. itertools offers lazy iterator algebra. functools supports caching, partial application and decorators. pathlib and os handle paths and operating-system interfaces. datetime, zoneinfo and time cover temporal concepts; logging provides structured diagnostic output.

## Correctness and portability
Use timezone-aware datetimes for instants; naive datetimes do not identify a unique point in global time. Prefer monotonic clocks for measuring durations. Use subprocess with argument lists and avoid shell=True for untrusted input. Use secrets rather than random for security-sensitive tokens.

## Resource and performance
Standard-library iterators can reduce intermediate allocations. Cache only when invalidation and memory bounds are understood. Avoid premature optimization; profile the actual workload.

## API design
Wrap standard-library APIs behind small domain-level interfaces when doing so clarifies policy, error handling or testability.