# Concurrency and Parallelism — Exercises

1. Implement a producer/consumer with queue.Queue.
2. Protect a shared counter with a lock and test invariants.
3. Use ThreadPoolExecutor for blocking tasks.
4. Use ProcessPoolExecutor for CPU work under a main guard.
5. Inject worker failures and propagate results/exceptions.
6. Benchmark sequential/thread/process implementations with realistic inputs.

Constraints: bounded work, deterministic shutdown, no shared mutable state without synchronization.