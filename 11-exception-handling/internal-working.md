# Exception Propagation Internals

When an exception is raised, Python searches the active call stack for a matching handler. If none is found, the exception propagates to the caller. finally suites and context-manager exit methods participate in cleanup during stack unwinding.

Exception objects carry traceback and causal information. Chaining with raise ... from ... preserves the underlying cause. ExceptionGroup/except* (Python 3.11+) allow structured handling of multiple failures.

Do not depend on exact traceback formatting or CPython frame internals. Preserve exceptions unless the current layer can add useful domain context or recover.

References: [Errors and exceptions](https://docs.python.org/3.12/tutorial/errors.html), [try statement](https://docs.python.org/3.12/reference/compound_stmts.html#the-try-statement), [PEP 654](https://peps.python.org/pep-0654/).