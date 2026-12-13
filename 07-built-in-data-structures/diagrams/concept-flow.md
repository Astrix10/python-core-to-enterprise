# Choosing a Collection

```mermaid
flowchart TD
 A[Required operation?] --> B{Key lookup?}
 B -->|yes| C[dict]
 B -->|no| D{Uniqueness / membership?}
 D -->|yes| E[set]
 D -->|no| F{Fixed record?}
 F -->|yes| G[tuple]
 F -->|no| H[list]
```

Choose based on required semantics and operations.