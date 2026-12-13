# Performance and Security — Questions and Worked Answers

## Beginner
1. **Profile first:** identify measured bottlenecks before changing code.
2. **timeit:** useful for controlled microbenchmarks, not a substitute for production measurements.
3. **tracemalloc:** traces Python allocations; it is not total process memory.

## Intermediate
4. **cProfile:** records call counts and timing statistics.
5. **eval/exec:** never execute untrusted input as code.
6. **secrets:** use for security-sensitive tokens; random is for simulation/statistics.
7. **Path traversal:** normalize/resolve paths and enforce an allowed root; do not trust user-supplied paths.

## Advanced
8. **Retry:** only retry transient failures when operation semantics make repetition safe.
9. **Cache:** define invalidation, size limits and concurrency behavior.
10. **Constant-time comparison:** use hmac.compare_digest for secret comparisons where timing leakage matters.
11. **Threat model:** identify assets, trust boundaries, attackers, impact and mitigations before choosing controls.

## Worked solution
For a slow function, profile with representative inputs, optimize the dominant cost, rerun correctness tests and benchmark the same workload. For tokens, use secrets.token_urlsafe rather than random.

## Exercises
Profile CPU and memory; add input size limits; prevent path traversal; remove secrets from logs; test retry idempotency and bounded resource behavior.