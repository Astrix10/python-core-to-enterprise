# Asyncio Internals and Scheduling

A coroutine suspends at await when its awaited object is not complete. The event loop schedules ready callbacks/tasks and integrates I/O readiness using platform-specific mechanisms. Task scheduling is cooperative, not preemptive.

TaskGroup provides structured child-task lifetime and aggregates failures. Cancellation is injected into coroutine execution; cleanup must be awaited carefully. asyncio synchronization primitives are designed for tasks in an event loop and are not thread-safe.

References: [asyncio](https://docs.python.org/3.12/library/asyncio.html), [Coroutines and Tasks](https://docs.python.org/3.12/library/asyncio-task.html), [PEP 654](https://peps.python.org/pep-0654/).