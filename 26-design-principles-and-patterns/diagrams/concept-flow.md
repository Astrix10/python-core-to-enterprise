# Design Pattern Selection Flow

```mermaid
flowchart TD
A[Identify changing behavior] --> B[Define stable contract]
B --> C{Does abstraction reduce coupling?}
C -->|Yes| D[Choose minimal pattern]
C -->|No| E[Keep simpler design]
D --> F[Inject dependency]
E --> F
F --> G[Test behavior and substitutability]
```

Patterns are tools, not goals.