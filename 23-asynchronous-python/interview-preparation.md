# Asynchronous Python — Interview Preparation

**Core explanation:** asyncio uses cooperative scheduling. Coroutines suspend at await points so the event loop can run other tasks. Blocking work stalls the loop. TaskGroup scopes child-task lifetime; cancellation and timeouts require deliberate cleanup.

**Follow-ups:** coroutine vs task; awaitables; event loop; TaskGroup; cancellation; exception groups; to_thread; bounded queues; async locks.

**Coding prompts:** bounded async worker pool; timeout-aware operation; cancellation-safe resource manager; offload blocking function.

**Evaluation:** structured lifetime, no event-loop blocking, cancellation safety, backpressure and tests.