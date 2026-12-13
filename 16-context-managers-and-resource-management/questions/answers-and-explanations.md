# Context Managers — Questions and Worked Answers

## Beginner
1. **Purpose:** deterministic setup and cleanup around a block.
2. **Protocol:** __enter__ returns the bound resource; __exit__ handles exit and receives exception details.
3. **with:** ensures exit logic is invoked when the suite ends or raises.

## Intermediate
4. **Suppression:** __exit__ returning truthy suppresses the active exception; use only when intentional.
5. **contextmanager:** code before yield is entry; code after yield is exit/cleanup.
6. **ExitStack:** manages a dynamic collection of context managers and callbacks.
7. **async with:** uses awaitable __aenter__/__aexit__ methods.

## Advanced
8. **Cleanup ordering:** nested managers unwind in reverse acquisition order.
9. **Failure-safe cleanup:** put release logic in finally or __exit__.
10. **Exception translation:** preserve the original cause when translating and avoid silently suppressing unrelated errors.

## Output-based
If an exception is raised inside a with block, __exit__ is called with exception information before propagation continues.

## Worked solution
Use contextlib.contextmanager and wrap yield in try/finally when cleanup must always run. Use ExitStack when the number of resources is known only at runtime.

## Exercises
Implement a managed temporary resource; test cleanup on exceptions; create an async context manager; demonstrate exception suppression and explain its risks.