# Functions — Advanced Theory

## Function objects and invocation
A def statement creates a function object and binds its name. Calling it evaluates arguments, binds them to parameters, executes the body in a local execution frame and returns the explicit result or None. Functions are first-class values: they can be assigned, passed, returned and stored.

## Parameter kinds and API design
Python supports positional-only parameters (before /), positional-or-keyword parameters, variadic positional (*args), keyword-only parameters (after *) and variadic keyword (**kwargs). Use keyword-only options for clarity. Default expressions are evaluated once when the function is defined; mutable defaults therefore persist between calls.

## Scope and closures
LEGB describes local, enclosing, global and built-in lookup. Assignment normally creates a local binding unless declared global or nonlocal. A closure retains access to cells in an enclosing scope after the outer function returns. Loop-created closures often exhibit late binding because they reference the same variable cell.

## Recursion and annotations
Every recursive algorithm needs a base case and measurable progress. Python does not guarantee tail-call elimination; use an explicit stack for unbounded depth. Annotations document intended types but do not enforce runtime types by default.

## Engineering practice
Separate validation, transformation and I/O. Prefer cohesive deterministic functions with explicit side effects. Use inspect.signature for introspection and functools.wraps when wrapping functions.