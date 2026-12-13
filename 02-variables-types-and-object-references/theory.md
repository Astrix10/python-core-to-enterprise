# Chapter 02 — Variables Types and Object References

## Core concepts

Names bind to objects; assignment does not copy objects. Python is dynamically and strongly typed. Distinguish equality (==), identity (is), mutability and aliasing. Core types: int, float, complex, bool, NoneType, str, list, tuple, set and dict. Use isinstance for type checks; conversions can fail with ValueError or TypeError.

## Practical example

See [examples/main.py](examples/main.py). Run it with:

```bash
python 02-variables-types-and-object-references/examples/main.py
```

## Engineering guidance
- Prefer readable, explicit code over clever constructs.
- Check edge cases and document assumptions.
- Use standard-library functionality where it is sufficient.
- Add type hints where they clarify contracts.
- Test behavior rather than implementation details.

## Common pitfalls
- Applying a feature without understanding its semantics.
- Ignoring empty inputs, invalid values or boundary conditions.
- Assuming CPython implementation details are guaranteed by the language.
- Optimizing without measurement.

## Further reading
- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [Python Language Reference](https://docs.python.org/3/reference/)
- [Python Standard Library](https://docs.python.org/3/library/)
- [Python FAQ](https://docs.python.org/3/faq/)
