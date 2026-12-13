# Function Call and Scope Flow

```mermaid
flowchart TD
A[Call expression] --> B[Evaluate arguments]
B --> C[Bind parameters]
C --> D[Create local execution frame]
D --> E[Execute function body]
E --> F{Return or exception?}
F -->|return| G[Return value to caller]
F -->|exception| H[Propagate to caller]
```

Name lookup follows local → enclosing → global → built-ins. Closures retain enclosing cells; default expressions are evaluated at definition time.