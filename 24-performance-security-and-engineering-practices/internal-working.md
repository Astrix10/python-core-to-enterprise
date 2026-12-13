# Performance and Security Tooling Internals

timeit isolates timing loops but can misrepresent production behavior. cProfile records call statistics; tracemalloc tracks Python memory allocations but not all native/process memory. sys.getsizeof reports shallow object size.

hashlib provides digest primitives; hmac.compare_digest supports timing-resistant comparisons for supported inputs; secrets uses operating-system-backed secure randomness. These primitives do not replace protocol design or threat modeling.

References: [Profilers](https://docs.python.org/3.12/library/profile.html), [timeit](https://docs.python.org/3.12/library/timeit.html), [tracemalloc](https://docs.python.org/3.12/library/tracemalloc.html), [secrets](https://docs.python.org/3.12/library/secrets.html), [hmac](https://docs.python.org/3.12/library/hmac.html).