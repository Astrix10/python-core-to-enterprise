# Concurrency Model Selection

```mermaid
flowchart TD
A[Workload profile] --> B{Blocking I/O?}
B -->|Yes| C[Threads]
B -->|No| D{CPU-bound Python?}
D -->|Yes| E[Processes or suitable native code]
D -->|No| F[Asyncio for cooperative I/O]
C --> G[Bound work and handle failures]
E --> G
F --> G
```

Measure serialization, scheduling and synchronization overhead.