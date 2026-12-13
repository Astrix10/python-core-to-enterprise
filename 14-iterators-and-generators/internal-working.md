# Iterator and Generator Internals

The iteration protocol repeatedly calls next(iterator) until StopIteration. A generator suspends its execution state at yield and resumes on the next advancement. Generator expressions use the same lazy protocol.

yield from delegates to a subiterator and forwards relevant values, exceptions and completion behavior. CPython generator frame storage is implementation-specific; rely on the documented protocol rather than frame layout.

References: [Iterator types](https://docs.python.org/3.12/library/stdtypes.html#iterator-types), [Yield expressions](https://docs.python.org/3.12/reference/expressions.html#yield-expressions), [PEP 380](https://peps.python.org/pep-0380/).