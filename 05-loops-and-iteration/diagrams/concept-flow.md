# Iterator Loop Flow

```mermaid
flowchart TD
 A[Iterable] --> B[iter iterable]
 B --> C[next iterator]
 C --> D{Value or StopIteration?}
 D -->|value| E[Run loop body]
 E --> C
 D -->|StopIteration| F[Loop else if no break]
```

This models the observable iterator protocol.