# Exercise Solutions — Variables, Types and Object References

For Exercise 4, a shallow snapshot can be explicit:

```python
from collections.abc import Sequence

def safe_snapshot(records: Sequence[dict[str, object]]) -> list[dict[str, object]]:
    """Copy the outer sequence and each record dictionary (nested values remain shared)."""
    return [record.copy() for record in records]
```

This contract deliberately copies one level. If nested mutable values must be isolated, use a domain-specific recursive copy or `copy.deepcopy` after considering custom objects and resources.

For Exercise 5, use a comprehension to create a new list rather than mutating the input. Test both returned values and that the original remains unchanged.

For Exercise 8, tuple hashing requires every member to be hashable. A tuple containing a list raises TypeError when hashed. Replace the list with an immutable tuple or use a stable immutable key.

Always test aliasing explicitly with mutations; equality-only assertions cannot prove independence.