# Engineering Improvement Loop

```mermaid
flowchart TD
A[Define workload/threat model] --> B[Measure baseline]
B --> C[Identify bottleneck or risk]
C --> D[Apply smallest justified change]
D --> E[Test correctness and security]
E --> F[Measure and review]
F --> G{Improved safely?}
G -->|Yes| H[Document]
G -->|No| C
```

Optimize from evidence; secure trust boundaries and resource limits.