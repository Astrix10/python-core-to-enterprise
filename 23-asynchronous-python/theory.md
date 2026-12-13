# Asynchronous Python — Advanced Theory

## Coroutines and event loop
An async def function creates a coroutine function; calling it creates a coroutine object. It runs when awaited or scheduled. The event loop coordinates tasks and I/O readiness. await suspends the current coroutine until an awaitable completes, allowing other tasks to progress.

## Concurrency and blocking
asyncio is cooperative: a task yields control at await points. CPU-heavy synchronous work and blocking I/O stall the event loop. Use asyncio.to_thread for blocking I/O that cannot be made async, or a process executor for CPU-heavy work.

## Tasks and structured concurrency
create_task schedules a coroutine. TaskGroup (Python 3.11+) provides structured task lifetime: child tasks are awaited as a group and failures are combined. Prefer structured concurrency over detached background tasks with unclear ownership.

## Cancellation and timeouts
Cancellation is delivered as CancelledError at an await point. Cleanup belongs in finally or async context managers; do not swallow cancellation casually. Use asyncio.timeout (3.11+) to bound operations and understand that cancellation is cooperative.

## Synchronization and queues
asyncio locks, events, semaphores and queues coordinate tasks within an event loop; they are not thread-safe substitutes for threading primitives. Bound queues to provide backpressure.

## Design
Keep async boundaries explicit, avoid mixing event-loop ownership, and test cancellation, timeout, partial failure and shutdown.