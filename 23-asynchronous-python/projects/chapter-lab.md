# Project Lab — Async Job Coordinator

Build an async coordinator that accepts jobs, runs bounded workers and aggregates results.

Requirements: TaskGroup for child lifetimes; asyncio.Queue with maxsize for backpressure; semaphore for external capacity; timeouts; cancellation-safe cleanup; clear error aggregation; no blocking calls on the event loop; tests for empty queues, worker failure and cancellation.

Milestones: sequential baseline → async workers → bounded queue → timeout/cancellation → failure tests → throughput analysis.

Acceptance: no detached tasks, bounded memory, correct shutdown and documented concurrency semantics.