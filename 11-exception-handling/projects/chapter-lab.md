# Project Lab — Resilient Configuration Loader

Build a configuration loader that reads text, parses values and validates domain constraints.

Requirements: distinguish I/O, parsing and validation failures; define focused custom exceptions; chain underlying causes; use context managers; never swallow unexpected programming errors; test cleanup and failure paths.

Milestones: define exception taxonomy → parse inputs → validate domain rules → add recovery boundary → test propagation and cleanup.

Acceptance: precise exception contracts, preserved causes, no broad silent except blocks and deterministic tests.