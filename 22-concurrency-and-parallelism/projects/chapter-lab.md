# Project Lab — Concurrent Batch Processor

Build a batch processor that supports sequential, threaded and process-based execution behind one interface.

Requirements: bounded concurrency; explicit task contract; deterministic result ordering; task exception propagation; graceful shutdown; process-safe main guard; avoid shared mutable state; benchmark CPU and I/O workloads separately; report runtime/build configuration.

Milestones: sequential baseline → thread executor → process executor → failure injection → benchmarks → recommendation.

Acceptance: correctness tests across modes, no unbounded task submission, measured overhead and documented GIL/runtime assumptions.