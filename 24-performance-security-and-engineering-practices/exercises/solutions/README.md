# Performance and Security — Worked Solution Guide

Profile representative workloads before changing code. Use cProfile for call-level CPU data and tracemalloc for Python allocations; neither alone describes all production resource use.

Resolve and validate paths against an allowed root, enforce size limits before parsing, and treat parsing as separate from domain validation. Use secrets for tokens and hmac.compare_digest for secret comparisons. Retry only transient failures when operations are idempotent and attempts are bounded.