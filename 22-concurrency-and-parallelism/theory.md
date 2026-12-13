# Concurrency and Parallelism — Advanced Theory

## Models
Concurrency structures overlapping tasks; parallelism executes tasks simultaneously. Choose threads for blocking I/O and shared-memory coordination, processes for CPU-bound Python work when process overhead is justified, and asyncio for high-concurrency cooperative I/O.

## Threads
Threads share process memory. Protect invariants with locks and synchronization primitives; do not assume compound operations are atomic. Avoid holding locks across slow I/O. Use queue for producer/consumer communication and ThreadPoolExecutor for bounded task execution.

## Processes
Processes have separate address spaces and communicate through serialization, pipes, queues or shared memory. Account for startup, pickling, process start methods and platform differences. Protect the main entry point for spawn-based environments.

## GIL and runtime versions
Traditional CPython builds use the GIL to serialize execution of Python bytecode in a process, limiting CPU-bound thread parallelism. Free-threaded CPython builds are available experimentally/optionally in newer releases; extension compatibility and performance characteristics differ. Never assume one universal runtime configuration.

## Correctness and resilience
Race conditions, deadlocks, starvation and cancellation require design. Use bounded queues, timeouts where appropriate, clear ownership and graceful shutdown. Measure end-to-end throughput, latency and resource cost.