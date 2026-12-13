# Chapter 08 — Functions — Theory

## Core concepts
Function definitions, parameter kinds, defaults, *args/**kwargs, return values, annotations, LEGB scope, closures, recursion, lambda and first-class functions. Avoid mutable defaults.

## Engineering guidance
Prefer readable, explicit code. Handle empty, invalid and boundary inputs. Use standard-library tools where sufficient. Add type hints where they clarify contracts. Test observable behavior, not incidental implementation details. Clearly label CPython-specific details and version dependencies.

## Common pitfalls
- Applying a feature without understanding its semantics.
- Ignoring error paths and boundary conditions.
- Treating implementation details as language guarantees.
- Optimizing without measurement.

## References
- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [Language Reference](https://docs.python.org/3/reference/)
- [Standard Library](https://docs.python.org/3/library/)
- [Python FAQ](https://docs.python.org/3/faq/)