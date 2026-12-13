# Chapter 06 — Strings and Text Processing

## Core concepts

Strings are immutable Unicode text sequences. Cover literals, indexing, slicing, methods, f-string formatting, encoding and decoding, bytes/bytearray and regular expressions. Distinguish text from encoded bytes and specify encodings at I/O boundaries.

## Practical example

See [examples/main.py](examples/main.py). Run it with:

```bash
python 06-strings-and-text-processing/examples/main.py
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
