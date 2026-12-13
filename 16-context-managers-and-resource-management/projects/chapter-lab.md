# Project Lab — Resource-Safe Batch Processor

Build a batch processor that acquires input/output files and a lock, processes records and guarantees cleanup on all paths.

Requirements: use with for ordinary resources; use ExitStack for dynamic resources; create one generator-based context manager; include an async context-manager exercise; define whether exceptions propagate or are translated; test partial acquisition and mid-stream failure.

Milestones: resource inventory → context-managed implementation → failure injection → cleanup tests → document lifetime guarantees.

Acceptance: no leaked handles/locks, reverse-order cleanup, no accidental exception suppression and deterministic tests.