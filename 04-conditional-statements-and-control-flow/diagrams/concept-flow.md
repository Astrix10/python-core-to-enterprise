# Decision Flow

```mermaid
flowchart TD
 A[Evaluate condition] --> B{Truthy?}
 B -->|yes| C[Run if suite]
 B -->|no| D{Next elif?}
 D -->|yes| A
 D -->|no| E[Run else suite]
 C --> F[Continue]
 E --> F
```

For match/case, test patterns in order and evaluate guards only after a pattern succeeds.