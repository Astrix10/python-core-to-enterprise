# Exception Propagation Flow

```mermaid
flowchart TD
A[Execute risky operation] --> B{Exception raised?}
B -->|No| C[try else suite]
B -->|Yes| D{Matching except?}
D -->|Yes| E[Handle or translate]
D -->|No| F[Propagate to caller]
C --> G[finally cleanup]
E --> G
F --> G
```

Catch where recovery is possible; preserve cause and always consider cleanup.