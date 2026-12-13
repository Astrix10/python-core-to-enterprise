# Async Task Lifecycle

```mermaid
flowchart TD
A[Coroutine function] --> B[Coroutine object]
B --> C[Schedule task]
C --> D[Run until await]
D --> E[Wait for I/O or awaitable]
E --> F[Resume task]
F --> G{Complete or cancelled?}
G -->|Complete| H[Return result]
G -->|Cancelled| I[Cleanup and propagate]
```

Use structured task scopes and explicit cancellation handling.