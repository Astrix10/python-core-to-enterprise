# Test Feedback Loop

```mermaid
flowchart TD
A[Define observable contract] --> B[Write focused test]
B --> C[Run test and inspect failure]
C --> D[Fix behavior]
D --> E[Run full suite and quality checks]
E --> F[Review coverage and missing cases]
F --> B
```

Coverage measures execution, not assertion quality or correctness.