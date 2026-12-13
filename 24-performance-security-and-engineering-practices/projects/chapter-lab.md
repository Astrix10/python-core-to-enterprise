# Project Lab — Hardened and Measured File Processor

Build a CLI that processes untrusted text files with explicit resource limits and measurable performance.

Requirements: validate path containment and file size; explicit encoding; safe parsing; no eval/pickle; structured logging without secrets; profile CPU and allocations; bounded memory; clear error codes; test malformed and adversarial inputs.

Milestones: threat model → input boundary → secure file handling → profile baseline → optimize bottleneck → security regression tests.

Acceptance: documented threat model, measurable before/after profile, bounded resource use and tests for hostile input.