# Decorators and Closures — Advanced Theory

## Functions as objects
Functions can be passed and returned. Nested functions can capture variables from enclosing scopes; the captured binding remains available through a closure after the outer call returns.

## Closure semantics
A closure captures cells, not necessarily the value at the moment the nested function is created. This explains late binding in loops. Use a factory function or bind a value explicitly when snapshot semantics are required.

## Decorators
A decorator is a callable that receives a function/class and returns a replacement. The @ syntax applies decorators at definition time. Decorator order is nested application: the closest decorator to def is applied first. Decorators may alter signatures and behavior, so preserve metadata with functools.wraps.

## Parameterized decorators
A decorator factory accepts configuration and returns the actual decorator. Keep configuration separate from wrapper execution. Handle positional and keyword arguments transparently with *args/**kwargs.

## Correctness and trade-offs
Decorators are suitable for cross-cutting behavior such as timing, caching and authorization policy, but hidden control flow can make debugging difficult. Prefer explicit composition when behavior materially changes the function contract.