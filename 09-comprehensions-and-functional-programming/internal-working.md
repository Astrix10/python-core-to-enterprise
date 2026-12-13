# Comprehension and Functional Internals

In Python 3, comprehension iteration variables do not leak into the enclosing scope. Generator expressions create generator objects and suspend execution between yielded values. map and filter return iterators and consume input lazily. any and all stop as soon as the final truth value is known.

CPython may optimize comprehension execution, but performance details can change by release. Benchmark on the target interpreter and workload; do not treat bytecode shape as a language guarantee.

References: [Comprehensions](https://docs.python.org/3.12/reference/expressions.html#displays-for-lists-sets-and-dictionaries), [Generator expressions](https://docs.python.org/3.12/reference/expressions.html#generator-expressions), [itertools](https://docs.python.org/3.12/library/itertools.html), [functools](https://docs.python.org/3.12/library/functools.html).