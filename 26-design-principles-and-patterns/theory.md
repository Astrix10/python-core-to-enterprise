# Design Principles and Patterns — Advanced Theory

## Design principles
High cohesion keeps related responsibilities together; low coupling limits dependency knowledge. SOLID is a set of heuristics: single responsibility, open/closed, Liskov substitution, interface segregation and dependency inversion. Apply them to reduce change cost, not as rigid ceremony.

## Composition and dependency inversion
Prefer composition when behavior can be delegated. Depend on stable abstractions at boundaries; inject collaborators such as clocks, repositories and message senders to make behavior testable.

## Common patterns
Strategy encapsulates interchangeable algorithms; Factory centralizes construction decisions; Adapter translates interfaces; Decorator adds behavior while preserving a contract; Observer publishes events to subscribers; Command represents an operation as an object/callable; Repository abstracts persistence concerns.

## Pythonic implementation
Use protocols/ABCs for contracts, callables for simple strategies, context managers for resource scopes and dataclasses for value records. Avoid unnecessary class hierarchies when a function or dictionary is clearer.

## Pattern selection
Start from the changing requirement and constraints. A pattern is useful only when it removes coupling or clarifies variation. Document trade-offs and test behavior at boundaries.