# Project Lab — Installable Command-Line Package

Create a package named text_catalog with a CLI and reusable library API.

Requirements: separate domain logic, CLI parsing and I/O; support python -m execution; provide __main__.py; avoid import-time file access; define public exports; add isolated import tests and CLI tests; document installation and execution from a clean environment.

Milestones: package layout → import graph → CLI entry point → tests → packaging metadata → clean-environment verification.

Acceptance: no circular imports, no sys.path hacks, import-safe modules and reproducible commands.