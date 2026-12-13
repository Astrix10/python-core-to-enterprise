# Chapter 03 — Operators and Expressions

## Core concepts

Cover arithmetic, comparison, logical, assignment, bitwise, membership and identity operators. Understand precedence, associativity, short-circuiting and truth-value testing. Prefer parentheses when they improve clarity; do not confuse bitwise operators with boolean operators.

## Practical example

See [examples/main.py](examples/main.py). Run it with:

```bash
python 03-operators-and-expressions/examples/main.py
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
