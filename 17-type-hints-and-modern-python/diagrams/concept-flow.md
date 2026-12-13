# Type Contract Flow

```mermaid
flowchart TD
A[External input] --> B[Runtime parsing/validation]
B --> C[Typed domain value]
C --> D[Static analysis of API usage]
D --> E[Implementation]
E --> F[Runtime tests]
```

Annotations support static tools and documentation; they do not automatically validate external values.