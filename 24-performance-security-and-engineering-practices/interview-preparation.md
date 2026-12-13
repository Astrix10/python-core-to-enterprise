# Performance, Security and Engineering — Interview Preparation

**Core explanation:** Measure representative workloads before optimizing. Profile CPU and allocations separately. Treat external data as untrusted, validate boundaries, avoid unsafe execution/deserialization, protect secrets and bound resource use.

**Follow-ups:** cProfile vs timeit; tracemalloc limits; caching; path traversal; eval/pickle risk; secrets vs random; timing-safe compare; retry idempotency; threat modeling.

**Coding prompts:** profile a hot path; secure a file processor; implement bounded retry; review a code sample for injection and resource-exhaustion risks.

**Evaluation:** evidence-based optimization, threat awareness, safe defaults, resilience and test coverage.