# Design Pattern Mechanics

Python's dynamic object model supports structural interfaces, first-class callables, descriptors and decorators. Many classic patterns become simpler: Strategy may be a callable; Factory may be a function; Adapter may be a thin wrapper. Protocols can describe structural contracts for static checking.

Patterns are design vocabulary, not runtime features. Their benefit depends on context; excessive abstraction adds indirection and maintenance cost.

References: [typing.Protocol](https://docs.python.org/3.12/library/typing.html#typing.Protocol), [abc](https://docs.python.org/3.12/library/abc.html), [dataclasses](https://docs.python.org/3.12/library/dataclasses.html).