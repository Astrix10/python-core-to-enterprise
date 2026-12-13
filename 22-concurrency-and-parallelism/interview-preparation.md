# Concurrency and Parallelism — Interview Preparation

**Core explanation:** Threads share memory and are useful for blocking I/O; processes isolate memory and can parallelize CPU-bound work at communication cost; asyncio cooperatively schedules I/O tasks. Synchronization protects invariants. The traditional CPython GIL is an implementation detail and free-threaded builds change assumptions.

**Follow-ups:** race/deadlock; lock granularity; queue; executor/future; process serialization; start methods; GIL; free-threaded CPython; backpressure.

**Coding prompts:** producer/consumer; bounded executor; parallel map with error handling; benchmark thread/process trade-offs.

**Evaluation:** correctness under interleavings, shutdown, resource bounds, portability and measured performance.