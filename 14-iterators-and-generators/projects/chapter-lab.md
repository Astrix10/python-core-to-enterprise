# Project Lab — Streaming Data Pipeline

Build a pipeline that reads records from an iterable, validates them, groups them into bounded batches and emits summaries.

Requirements: custom iterable/iterator abstraction; generator-based transformation; clear one-shot semantics; explicit resource lifetime; yield from delegation; tests for empty input, partial final batch, early termination and invalid records.

Milestones: define iterator contract → implement generator stages → compose pipeline → test exhaustion/cancellation → measure peak memory.

Acceptance: bounded intermediate memory, correct StopIteration behavior, no resource leaks and documented laziness trade-offs.