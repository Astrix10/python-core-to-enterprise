# Eager and Lazy Transformation Flow

```mermaid
flowchart TD
A[Iterable source] --> B[Transform]
B --> C[Filter]
C --> D{Materialize?}
D -->|No| E[Lazy iterator]
D -->|Yes| F[Collection]
E --> G[Consume on demand]
F --> H[Repeatable/indexable result]
```

Lazy pipelines defer work and reduce intermediate allocations; eager collections trade memory for repeatability and inspection.