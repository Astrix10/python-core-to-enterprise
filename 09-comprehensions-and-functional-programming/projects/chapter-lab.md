# Project Lab — Lazy Log Analytics Pipeline

Build a standard-library-only pipeline that reads records and computes summaries without loading the full input into memory.

Requirements: separate parsing, filtering, transformation and aggregation; use generators for streaming; handle malformed records explicitly; provide a pure aggregation function; compare eager and lazy approaches using time and peak-memory measurements; test one-shot iterables and empty input.

Milestones: define record contract → parser → lazy stages → aggregation → benchmark → document trade-offs.

Acceptance: no unnecessary full-input materialization, deterministic tests, clear error policy and memory/complexity analysis.