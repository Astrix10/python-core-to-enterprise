# Asynchronous Python — Questions and Worked Answers

## Beginner
1. **Coroutine:** object representing suspended async function execution.
2. **await:** suspends the current coroutine until an awaitable completes.
3. **Event loop:** schedules tasks and coordinates asynchronous I/O.

## Intermediate
4. **Concurrency:** tasks interleave at suspension points; they do not automatically run Python code in parallel.
5. **Blocking call:** stalls the event loop and delays every task on it.
6. **TaskGroup:** structured concurrency scope that awaits child tasks and aggregates failures (Python 3.11+).
7. **Cancellation:** delivered cooperatively at await points; cleanup should run in finally.

## Advanced
8. **asyncio.to_thread:** runs blocking synchronous work in a worker thread.
9. **Backpressure:** bounded queues limit producer speed and memory growth.
10. **Async lock:** coordinates tasks in one event loop; it is not a thread lock.
11. **Timeout:** cancellation-based; operation cleanup and partial side effects still need design.

## Output-based
asyncio.sleep(0) suspends the current task and gives the event loop an opportunity to schedule other ready work.

## Worked solution
Use TaskGroup for related concurrent operations so child lifetimes are scoped. Retrieve results after the group exits. If one task fails, handle the resulting exception group at the owning boundary.

## Exercises
Build a bounded async producer/consumer; add timeout and cancellation; offload blocking I/O; test partial task failure and graceful shutdown.