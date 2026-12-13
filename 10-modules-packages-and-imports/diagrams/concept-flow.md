# Import Resolution Flow

```mermaid
flowchart TD
A[import statement] --> B{Module in sys.modules?}
B -->|Yes| C[Reuse cached module]
B -->|No| D[Find module spec]
D --> E[Loader creates module]
E --> F[Execute module body]
F --> G[Cache and bind names]
```

Module-level code executes during import. Keep imports safe and dependency direction acyclic.