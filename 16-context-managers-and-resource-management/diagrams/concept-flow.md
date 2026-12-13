# Context Manager Lifecycle

```mermaid
flowchart TD
A[Evaluate manager] --> B[__enter__]
B --> C[Execute with suite]
C --> D{Exception?}
D -->|No| E[__exit__(None)]
D -->|Yes| F[__exit__(exception)]
F --> G{Suppress?}
G -->|No| H[Propagate]
G -->|Yes| I[Continue]
E --> I
```

Acquire and release resources deterministically; suppression must be deliberate.