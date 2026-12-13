# Chapter 04 — Conditional Statements and Control Flow

## Core concepts

Use if/elif/else, truthiness, conditional expressions and match/case (Python 3.10+). Understand break, continue, pass and loop else. Conditions evaluate objects through truth-value testing; empty containers and numeric zero are falsy.

## Practical example

See [examples/main.py](examples/main.py). Run it with:

```bash
python 04-conditional-statements-and-control-flow/examples/main.py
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
