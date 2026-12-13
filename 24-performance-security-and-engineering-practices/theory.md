# Performance, Security and Engineering Practices — Advanced Theory

## Measure before optimizing
Define a performance hypothesis and representative workload. Use timeit for microbenchmarks, cProfile for call-level profiling and tracemalloc for Python allocation tracing. Measure latency, throughput, memory and tail behavior; avoid optimizing synthetic workloads only.

## Algorithmic and allocation costs
Choose appropriate data structures and avoid unnecessary copies/materialization. Cache only when keys, invalidation, memory bounds and concurrency are understood. Prefer readable code unless measurement identifies a real bottleneck.

## Input and execution security
Treat external data as untrusted. Validate types, size, encoding and domain constraints. Avoid eval/exec on untrusted content, shell interpolation, unsafe deserialization and path traversal. Use secrets for security tokens and constant-time comparison where appropriate.

## Secrets and cryptography
Do not hard-code credentials or log secrets. Use established cryptographic libraries for cryptographic protocols; the standard library's hashlib/hmac/secrets support primitives but not a complete secure system design. Keep dependencies updated and minimize attack surface.

## Reliability
Use explicit timeouts, bounded queues, resource limits, graceful shutdown and actionable logging. Design retries only for transient/idempotent operations and use backoff with jitter where appropriate.

## Maintainability
Keep modules cohesive, APIs typed and errors explicit. Automate formatting, linting, testing, type checks and dependency audits.