# Concurrency and Parallelism — Worked Solution Guide

Use queue.Queue for thread-safe producer/consumer coordination and a lock around compound shared-state invariants. Keep critical sections short. Use ThreadPoolExecutor for I/O-bound tasks; use ProcessPoolExecutor for CPU-bound work when serialization/startup costs are justified.

Always retrieve Future results so exceptions surface. Bound submission/queues, handle cancellation, and shut down executors with context managers. Benchmark including setup and data-transfer costs.