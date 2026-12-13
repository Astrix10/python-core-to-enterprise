# Exception Handling — Interview Preparation

**Core explanation:** Exceptions represent abnormal control flow. Python searches the call stack for a matching handler; finally and context managers support cleanup. Catch exceptions where recovery or meaningful translation is possible, and preserve causal context with exception chaining.

**Follow-ups:** BaseException vs Exception; else/finally; bare raise; exception chaining; custom exception design; assert caveats; ExceptionGroup and except*.

**Coding prompts:** build a configuration parser with domain exceptions; ensure cleanup on failure; design retries only for transient failures.

**Evaluation:** precise exception scope, causal context, cleanup correctness, recovery design and tests.