# Packaging Lifecycle

```mermaid
flowchart TD
A[Project source] --> B[pyproject.toml metadata]
B --> C[Build frontend]
C --> D[Build backend]
D --> E[Wheel and sdist]
E --> F[Clean environment install]
F --> G[Smoke tests and release]
```

Verify built artifacts outside the source checkout.