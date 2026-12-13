# Project Lab — Standard-Library Operations Toolkit

Build a CLI that summarizes event records, groups them by category, parses timezone-aware timestamps, logs diagnostics and optionally invokes a child process.

Requirements: collections/itertools for aggregation; datetime/zoneinfo for time; logging with configurable levels; subprocess with safe argument lists; pathlib for files; explicit errors and tests.

Milestones: event model → aggregation → time normalization → logging → subprocess adapter → integration tests.

Acceptance: portable path handling, no unsafe shell interpolation, correct duration measurement, deterministic tests and documented platform assumptions.