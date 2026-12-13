# Projects and Capstones — Questions and Worked Answers

## Beginner
1. **Requirements:** define user-visible behavior and acceptance criteria before implementation.
2. **Vertical slice:** deliver one end-to-end capability through all necessary layers.
3. **README:** provide setup, execution, tests, configuration and usage examples.

## Intermediate
4. **Composition root:** the place where concrete dependencies are created and wired.
5. **Domain vs adapter:** domain owns policy; adapters handle external systems.
6. **Dependency injection:** provide collaborators from outside to improve testability and flexibility.
7. **Architecture decision record:** captures context, decision, alternatives and consequences.

## Advanced
8. **Idempotency:** repeating an operation has the same intended effect; critical for safe retries.
9. **Operational readiness:** logging, resource limits, graceful shutdown, error policy and runbook.
10. **Reproducibility:** document interpreter, dependencies, build and environment assumptions.

## Worked solution
For a task service, inject a mutable mapping as a storage boundary. Validate task identity/title in the service, raise a domain-specific exception for duplicates, and test with a plain dict fake. Replace the adapter without changing domain rules.

## Exercises
Turn a problem statement into acceptance criteria; draw module dependencies; implement one vertical slice; add tests/CI; document an ADR; run from a clean environment.