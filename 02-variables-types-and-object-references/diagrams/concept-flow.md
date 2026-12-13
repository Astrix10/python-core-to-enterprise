# Name Binding and Aliasing

```mermaid
flowchart TD
 A[name = object] --> B[Name refers to object]
 B --> C{Assign another name?}
 C -->|yes| D[Second name aliases same object]
 C -->|copy| E[New outer object]
 D --> F[Mutation visible through both names]
 E --> G[Shallow copy may share nested objects]
```

Conceptual reference relationships, not a physical memory layout.