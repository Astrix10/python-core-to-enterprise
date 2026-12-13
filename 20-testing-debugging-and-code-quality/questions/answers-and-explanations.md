# Testing and Quality — Questions and Worked Answers

## Beginner
1. **Unit test:** verifies a focused behavior in isolation.
2. **Integration test:** verifies collaboration across components or boundaries.
3. **AAA:** arrange inputs, act on the system, assert observable outcomes.

## Intermediate
4. **Mock vs fake:** a mock records/configures interactions; a fake is a working lightweight implementation.
5. **Patch location:** patch the name looked up by the code under test.
6. **Coverage:** indicates executed code, not whether assertions are meaningful.
7. **Determinism:** control time, randomness, external services and shared state.

## Advanced
8. **Over-mocking:** couples tests to implementation and can allow broken behavior to pass.
9. **Property-based reasoning:** test invariants across a range of generated inputs, not just examples.
10. **CI gates:** automate repeatable checks but retain human review and production observability.

## Worked solution
For percentage(), test a normal value, zero boundary, upper boundary, invalid negative part, part greater than whole and non-positive denominator. Assert the exact exception type and useful message where it is part of the contract.

## Exercises
Add tests for a file parser using temporary directories; fake a clock; patch an external adapter at lookup site; test error paths; inspect coverage gaps and improve assertions.