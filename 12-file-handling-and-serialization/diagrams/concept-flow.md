# Safe File Processing Flow

```mermaid
flowchart TD
A[External bytes/text] --> B[Open with explicit mode/encoding]
B --> C[Parse format]
C --> D[Validate domain data]
D --> E[Transform]
E --> F[Write temporary output]
F --> G[Close and replace destination]
```

Parsing success is not domain validation. Pickle is unsafe for untrusted data.