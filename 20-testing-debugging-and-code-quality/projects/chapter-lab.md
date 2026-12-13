# Project Lab — Testable Command-Line Application

Build a small CLI with domain logic, file adapter and logging. Design it for deterministic testing.

Requirements: unit tests for domain functions; integration tests for file behavior; inject clock and external dependencies; use mocks only at true boundaries; test errors and cleanup; configure lint/type/test commands; add CI instructions.

Milestones: define contracts → isolate domain → add adapters → unit tests → integration tests → quality gates.

Acceptance: repeatable tests, no network dependency in unit suite, meaningful assertions, documented commands and no secrets in logs.