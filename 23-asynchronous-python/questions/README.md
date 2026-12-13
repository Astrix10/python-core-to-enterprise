# Asynchronous Python — Complete Question Bank

## Beginner
1. What is a coroutine?
2. What does await do?
3. What is an event loop?
4. What is a Task?
5. What is cancellation?

## Intermediate
1. Explain cooperative scheduling.
2. Why does blocking I/O stall the event loop?
3. What does TaskGroup guarantee?
4. How does asyncio.to_thread help?
5. Why use bounded asyncio.Queue?

## Advanced
1. Design cancellation-safe cleanup.
2. Explain exception groups from TaskGroup.
3. Distinguish concurrency from parallel execution.
4. Design timeout policy for nested operations.
5. Prevent detached task leaks and unbounded task creation.

## Output prediction
await asyncio.sleep(0) yields control so other ready tasks may run.

## Scenario
An async server has high latency because one handler performs CPU-heavy work synchronously. Diagnose and redesign.

See [worked answers](answers-and-explanations.md).