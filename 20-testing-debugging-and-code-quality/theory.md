# Testing, Debugging and Code Quality — Advanced Theory

## Test design
Unit tests isolate a behavior and verify observable contracts. Integration tests verify collaboration between components; end-to-end tests exercise a complete user workflow. Keep tests deterministic, independent and fast enough to run frequently.

## unittest and test structure
Use unittest.TestCase or pytest if the project explicitly adopts it. Arrange-Act-Assert makes intent visible. Parameterize boundary cases; test exceptions and side effects as well as happy paths. Avoid tests coupled to private implementation details.

## Doubles and isolation
Mocks are useful for verifying interactions at external boundaries, but excessive mocking can test the mock setup rather than behavior. Prefer fakes or in-memory adapters when they provide clearer contracts.

## Debugging and observability
Use tracebacks, breakpoints, logging and minimal reproductions. Log useful context without secrets. Assertions express developer invariants; runtime validation must use explicit checks.

## Quality gates
Use formatters, linters, type checkers, coverage and CI as feedback, not as proof of correctness. Coverage measures execution, not assertion quality. Review tests for meaningful failure detection.

## Design for testability
Inject clocks, random sources and external clients rather than hard-coding global dependencies. Make side effects explicit and keep domain logic deterministic.