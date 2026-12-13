# Iterator Advancement Flow

```mermaid
flowchart TD
A[Iterable] --> B[iter()]
B --> C[Iterator]
C --> D[next()]
D --> E{Value available?}
E -->|Yes| F[Yield value]
F --> D
E -->|No| G[StopIteration]
```

Generators suspend at yield and resume when the consumer requests another value.