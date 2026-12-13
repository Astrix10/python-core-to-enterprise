# Decorators and Closures — Questions and Worked Answers

## Beginner
1. **Closure:** a nested function retaining access to variables from an enclosing scope.
2. **Decorator:** a callable that accepts a callable and returns a replacement.
3. **@ syntax:** applies the decorator to the function at definition time.

## Intermediate
4. **Late binding:** closures may share a cell whose value changes later; capture explicitly when snapshot behavior is intended.
5. **wraps:** preserves metadata and exposes __wrapped__ for introspection.
6. **Decorator order:** @outer @inner def f is equivalent to f = outer(inner(f)).
7. **Decorator factory:** a function returning a decorator, usually to accept configuration.

## Advanced
8. **ParamSpec:** preserves callable parameter typing through wrappers.
9. **Signature transparency:** wraps helps introspection but does not guarantee behavioral equivalence.
10. **Design caution:** avoid decorators that hide important control flow or change error/return contracts unexpectedly.

## Output-based
Applying two decorators nests calls; the inner decorator is applied to the original function first, then the outer decorator wraps its result.

## Worked solution
A parameterized timing decorator separates configuration (label) from wrapper execution, uses try/finally so timing is reported even if the function raises, and uses wraps to preserve metadata.

## Exercises
Implement retry with bounded attempts; preserve metadata; test exceptions; demonstrate closure late binding and its remedy.