# Context Managers — Complete Question Bank

## Beginner
1. What is a context manager?
2. What do __enter__ and __exit__ do?
3. Why use with?
4. What does a truthy __exit__ return mean?
5. What is contextlib.contextmanager?

## Intermediate
1. Explain cleanup on exceptions.
2. Compare nested with and ExitStack.
3. Explain async context managers.
4. How does a generator context manager split entry/exit?
5. Why should exception suppression be rare?

## Advanced
1. Manage resources acquired dynamically.
2. Design rollback for partial acquisition.
3. Explain exception masking during cleanup.
4. Test cancellation-safe async resource handling.
5. Define resource ownership across API boundaries.

## Output prediction
An exception raised inside with is passed to __exit__ before propagation or suppression.

## Scenario
A service acquires three resources and the second acquisition fails. Ensure the first resource is released.

See [worked answers](answers-and-explanations.md).