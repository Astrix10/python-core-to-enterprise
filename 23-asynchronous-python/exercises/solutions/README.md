# Asynchronous Python — Worked Solution Guide

Use asyncio.run once at the program boundary. Use TaskGroup for related child tasks and await results after the group exits. Use Queue(maxsize=N) to apply backpressure. Handle CancelledError carefully; cleanup belongs in finally and cancellation should normally propagate after cleanup.

Use asyncio.to_thread for blocking I/O that cannot be made async. CPU-heavy Python work generally needs a process strategy or a native operation that releases the GIL. Test timeout, cancellation and partial failure.