# Type Hints and Modern Python — Advanced Theory

## Static intent vs runtime behavior
Annotations describe intended types and support IDEs, linters and static analyzers. Python does not enforce ordinary annotations at runtime. Use validation at trust boundaries; static typing complements rather than replaces runtime checks.

## Core typing constructs
Use built-in generics such as list[str] and dict[str, int], unions with |, and collections.abc interfaces for iterable/callable contracts. Any disables checking for a value; object requires callers to narrow before using specialized operations. Prefer precise types over Any.

## Structural and nominal typing
Protocols describe required operations structurally. ABCs provide nominal inheritance and may supply shared implementation. TypedDict describes dictionary-shaped records; Literal restricts a value to a fixed set; NewType creates a distinct static type over an underlying runtime value.

## Generics and variance
TypeVar and Generic support reusable typed abstractions. ParamSpec and TypeVarTuple support callable and variadic generic patterns. Variance describes safe substitution relationships; mutable containers are generally invariant because writes can violate narrower element types.

## Modern syntax
Python 3.10 introduced union syntax and match/case; 3.11 added Self, ExceptionGroup and TypeVarTuple; 3.12 added the type statement and new generic parameter syntax (PEP 695). State the minimum version for syntax used.

## Design
Type public boundaries, avoid overcomplicated annotations, and test runtime behavior separately.