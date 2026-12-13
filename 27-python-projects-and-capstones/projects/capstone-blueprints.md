# Capstone Blueprints

## 1. CLI Task Manager
Requirements: create/list/complete/delete tasks; persist JSON safely; validate input; filter/sort; provide help and exit codes. Acceptance: tests for all commands, atomic file replacement strategy, clean install and user documentation.

## 2. Log Analysis Toolkit
Requirements: stream large files; parse timestamps; aggregate by severity; handle malformed records; output summaries. Acceptance: bounded memory, benchmark, deterministic fixtures and clear error report.

## 3. Concurrent File Processor
Requirements: sequential and concurrent modes; bounded work queue; cancellation/shutdown; per-file errors; summary report. Acceptance: no leaked handles, deterministic result ordering and measured speedup.

## 4. Package Release Project
Requirements: typed reusable library, CLI entry point, pyproject metadata, wheel/sdist, tests and CI. Acceptance: clean installation and documented release process.

For every capstone submit: requirements, architecture diagram, module map, tests, performance/security notes, run instructions and retrospective.