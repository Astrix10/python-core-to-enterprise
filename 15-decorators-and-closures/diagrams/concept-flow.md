# Decorator Application Flow

```mermaid
flowchart TD
A[Define function] --> B[Create function object]
B --> C[Apply inner decorator]
C --> D[Apply outer decorator]
D --> E[Bind decorated name]
E --> F[Call wrapper]
F --> G[Delegate to wrapped callable]
```

Use wraps for metadata and preserve argument, return and exception contracts.