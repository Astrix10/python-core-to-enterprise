# Exception Handling — Complete Question Bank

## Beginner
1. Syntax error vs runtime exception?
2. What does try/except do?
3. When does finally run?
4. What is exception propagation?
5. Why avoid bare except?

## Intermediate
1. Explain try/except/else/finally.
2. Compare raise and raise from.
3. Design a domain exception hierarchy.
4. When is assert inappropriate?
5. Where should an exception be caught?

## Advanced
1. Explain ExceptionGroup and except*.
2. Design a retry policy for transient failures only.
3. Preserve causes while translating low-level failures.
4. Prevent cleanup code from masking the original exception.
5. Distinguish recovery from error suppression.

## Output prediction
A finally suite executes before an uncaught exception continues propagating.

## Scenario
A service catches Exception, logs and returns None for every failure. Redesign its error contract and recovery boundaries.

See [worked answers](answers-and-explanations.md).