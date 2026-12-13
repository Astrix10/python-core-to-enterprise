# Performance and Security — Complete Question Bank

## Beginner
1. Why profile before optimizing?
2. What does cProfile measure?
3. What does tracemalloc measure?
4. Why avoid eval on untrusted input?
5. Why use secrets for tokens?

## Intermediate
1. Compare timeit and cProfile.
2. Explain path traversal.
3. Why is pickle unsafe for untrusted data?
4. When is retry safe?
5. What should a cache policy define?

## Advanced
1. Build a threat model for file processing.
2. Explain timing-safe comparison.
3. Design resource-exhaustion defenses.
4. Separate CPU profiling from memory profiling.
5. Define safe logging and secret management.

## Output prediction
A benchmark result is meaningful only when the compared implementations perform equivalent work on representative input.

## Scenario
A file-processing service is vulnerable to oversized inputs and path traversal. Design layered controls and tests.

See [worked answers](answers-and-explanations.md).