# Exception Handling — Questions and Worked Answers

## Beginner
1. **SyntaxError vs exception:** syntax errors prevent code from being parsed; runtime exceptions occur during execution.
2. **try/except:** place risky operations in try and handle only expected failures in except.
3. **finally:** executes during normal and exceptional control flow, making it useful for cleanup.

## Intermediate
4. **else:** executes only if the try suite completes without an exception.
5. **raise:** re-raises the active exception with bare raise; raise NewError from exc establishes explicit cause.
6. **assert:** checks developer invariants; do not use it to validate untrusted input.
7. **Custom exceptions:** derive from Exception and express domain-specific failure.

## Advanced
8. **Narrow handlers:** catching too broadly can conceal programming defects.
9. **ExceptionGroup:** represents multiple exceptions; except* handles matching subgroups (Python 3.11+).
10. **Recovery boundary:** catch where the program can retry, translate, compensate or provide a useful user response.

## Output-based
If a function raises ValueError inside try and finally prints "cleanup", the cleanup line runs before the exception propagates unless a handler catches it.

## Worked solution
Use a custom ConfigurationError and chain ValueError with raise ... from exc when converting invalid configuration text. Validate numeric range separately so parse failure and domain failure remain distinguishable.

## Exercises
Design a small exception hierarchy; test chaining; verify cleanup after failure; avoid catching BaseException; test ExceptionGroup handling on Python 3.11+.