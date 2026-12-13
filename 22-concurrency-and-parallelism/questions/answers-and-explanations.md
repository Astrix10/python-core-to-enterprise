# Concurrency and Parallelism — Questions and Worked Answers

## Beginner
1. **Concurrency vs parallelism:** concurrency is overlapping progress; parallelism is simultaneous execution.
2. **Thread:** execution flow sharing process memory.
3. **Process:** independent address space with higher communication/startup costs.

## Intermediate
4. **Thread use:** often suitable for blocking I/O and shared-memory coordination.
5. **Process use:** often suitable for CPU-bound work when serialization/startup overhead is acceptable.
6. **Lock:** protects a critical section; keep it narrow.
7. **Future:** represents eventual completion and exposes result/exception.

## Advanced
8. **Race condition:** outcome depends on interleaving; protect invariants, not just individual statements.
9. **Deadlock:** cyclic waiting; establish lock ordering and avoid blocking while holding locks.
10. **GIL:** CPython implementation detail; traditional builds limit parallel Python bytecode execution in one process.
11. **Free-threaded build:** optional CPython configuration from 3.13; extension support and performance vary.

## Worked solution
For independent blocking tasks, use ThreadPoolExecutor with a bounded worker count and a context manager. Retrieve results so task exceptions propagate. For CPU-bound work, benchmark ProcessPoolExecutor including serialization overhead.

## Exercises
Implement a producer/consumer queue; reproduce and fix a race; benchmark threads vs processes for I/O and CPU workloads; handle worker exceptions and shutdown.