# Chapter 10 — Modules Packages and Imports — Theory

## Core concepts
Module and package layout, import forms, __init__.py, relative imports, sys.path, caching, circular imports, namespace packages and import side effects.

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