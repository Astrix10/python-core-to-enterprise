# Concurrency Internals

Threads share address space and object references; synchronization controls visibility and compound state transitions. Processes isolate memory and typically exchange serialized data or explicit shared-memory buffers. Executor futures represent eventual completion and propagate task exceptions when results are retrieved.

The GIL is a CPython runtime detail, not a Python language guarantee. Python 3.13 introduced an optional free-threaded CPython build; behavior depends on build and extension support. Do not extrapolate benchmarks across builds or versions.

References: [threading](https://docs.python.org/3.12/library/threading.html), [multiprocessing](https://docs.python.org/3.12/library/multiprocessing.html), [concurrent.futures](https://docs.python.org/3.12/library/concurrent.futures.html), [PEP 703](https://peps.python.org/pep-0703/).