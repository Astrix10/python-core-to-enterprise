# Performance and Security — Exercises

1. Profile a CPU-bound function with cProfile.
2. Compare allocations with tracemalloc.
3. Validate file paths remain under an allowed root.
4. Add file-size and input-record limits.
5. Replace random token generation with secrets.
6. Implement bounded retry for an idempotent transient operation.

Constraints: no unsafe eval/pickle, no secrets in logs, measure before/after and test adversarial inputs.