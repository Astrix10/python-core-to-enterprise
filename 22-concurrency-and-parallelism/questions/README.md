# Concurrency and Parallelism — Complete Question Bank

## Beginner
1. Concurrency vs parallelism?
2. Thread vs process?
3. What is a race condition?
4. What is a lock?
5. What does Future represent?

## Intermediate
1. Choose threads for which workload?
2. Choose processes for which workload?
3. Explain deadlock.
4. Why use bounded queues?
5. Why must process entry points be guarded?

## Advanced
1. Explain traditional CPython GIL limitations.
2. Explain free-threaded CPython and extension compatibility.
3. Design graceful worker shutdown.
4. Analyze serialization overhead in process pools.
5. Diagnose lock contention and starvation.

## Output prediction
ThreadPoolExecutor.map returns results in input order even if tasks complete in a different order.

## Scenario
A CPU-bound workload becomes slower with more threads. Explain the likely runtime/overhead cause and propose a measured alternative.

See [worked answers](answers-and-explanations.md).