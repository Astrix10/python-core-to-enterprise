# Runtime Inspection Flow

```mermaid
flowchart TD
A[Python source and objects] --> B[Language-defined protocols]
B --> C[Implementation runtime]
C --> D[Inspection tools: dis, inspect, gc]
D --> E[Observe and measure]
E --> F[Separate portable behavior from implementation detail]
```

Do not make correctness depend on bytecode, object layout or CPython reference-count timing.