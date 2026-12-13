# Context Managers — Interview Preparation

**Core explanation:** Context managers define resource setup and teardown around a with block. __enter__/__exit__ provide the synchronous protocol; contextlib simplifies generator-based managers; ExitStack handles dynamic resource collections. Async variants support awaitable acquisition and release.

**Follow-ups:** __exit__ suppression; exception propagation; cleanup order; contextmanager; ExitStack; async with.

**Coding prompts:** implement a lock/file manager; manage a dynamic resource list; test cleanup after partial failure.

**Evaluation:** lifetime correctness, failure handling, suppression policy, async semantics and tests.