# Project Lab — Durable JSON/CSV Import-Export Tool

Build a CLI that imports CSV records, validates them, writes normalized JSON and exports selected fields back to CSV.

Requirements: pathlib paths; explicit UTF-8; newline handling for CSV; schema/domain validation; safe temporary-file replacement; useful errors for missing, inaccessible and malformed input; never load untrusted pickle; tests using temporary directories.

Milestones: define record schema → parse CSV → validate → serialize JSON → export CSV → test failures and replacement behavior.

Acceptance: reproducible output, no hard-coded platform separators, deterministic tests and documented atomicity/durability limitations.