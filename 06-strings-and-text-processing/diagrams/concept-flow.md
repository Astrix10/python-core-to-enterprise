# Text and Bytes Boundary

```mermaid
flowchart LR
 A[Unicode text: str] -->|encode UTF-8| B[bytes]
 B --> C[File or network]
 C --> D[bytes]
 D -->|decode UTF-8| E[Unicode text: str]
```

Use the correct encoding at the boundary.