# Chapter 12 — File Handling and Serialization — Theory

## Core concepts
Use open with context managers, pathlib, encodings, binary files, JSON, CSV and temporary files. Treat pickle as unsafe for untrusted input.

## Engineering guidance
Prefer readable code, handle boundary and error cases, use standard-library tools where sufficient, add useful type hints and test observable behavior. Label CPython-specific details and version dependencies explicitly.

## Common pitfalls
- Ignoring edge cases and invalid inputs.
- Treating implementation details as language guarantees.
- Optimizing without measurement.

## References
- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [Language Reference](https://docs.python.org/3/reference/)
- [Standard Library](https://docs.python.org/3/library/)