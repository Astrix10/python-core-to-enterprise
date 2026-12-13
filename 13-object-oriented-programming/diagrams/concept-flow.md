# Object-Oriented Design Flow

```mermaid
flowchart TD
A[Requirements and invariants] --> B[Identify entities/value objects]
B --> C[Define public behavior]
C --> D{True subtype?}
D -->|Yes| E[Inheritance and MRO]
D -->|No| F[Composition and delegation]
E --> G[Test contracts]
F --> G
```

Prefer composition unless substitutability is real and behaviorally valid.