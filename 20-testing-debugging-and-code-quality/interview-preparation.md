# Testing and Code Quality — Interview Preparation

**Core explanation:** Tests should verify observable contracts at the right level: unit, integration and end-to-end. Determinism comes from controlling external dependencies. Mocks are useful at boundaries but excessive mocking couples tests to implementation. Coverage alone does not prove correctness.

**Follow-ups:** AAA; fixture lifecycle; patch location; fake vs mock; flaky tests; branch coverage; property-based testing; CI quality gates.

**Coding prompts:** write boundary-focused tests; fake a clock; test a parser with temporary files; refactor a function to inject dependencies.

**Evaluation:** meaningful assertions, isolation, determinism, failure diagnostics and maintainability.