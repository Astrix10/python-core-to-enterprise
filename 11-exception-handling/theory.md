# Chapter 11 — Exception Handling — Theory

## Core concepts
Exception hierarchy, propagation, try/except/else/finally, raise, custom exceptions, chaining and assertions. Catch specific exceptions and preserve context.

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