# Expression Evaluation

```mermaid
flowchart TD
 A[Source expression] --> B[Parse according to grammar]
 B --> C[Apply precedence and associativity]
 C --> D[Evaluate operands]
 D --> E{Short circuit?}
 E -->|yes| F[Return selected operand]
 E -->|no| G[Evaluate remaining operation]
 F --> H[Result]
 G --> H
```

Conceptual guide, not a bytecode specification.