# Iterators and Generators — Complete Question Bank

## Beginner
1. Define iterable and iterator.
2. What does next() do?
3. What signals exhaustion?
4. What does yield do?
5. Why are generators lazy?

## Intermediate
1. Compare iterator and iterable reuse.
2. Explain generator expression exhaustion.
3. What does yield from delegate?
4. Explain send/throw/close.
5. How do you manage resources in a generator?

## Advanced
1. Implement a custom iterator with invariants.
2. Design a streaming pipeline with bounded memory.
3. Explain generator cancellation and early consumer termination.
4. Compare materialization with lazy iteration.
5. Diagnose a generator that silently loses records.

## Output prediction
After next(g), list(g) contains only the remaining yielded values.

## Scenario
A generator opens a file and a consumer stops early. Design deterministic resource cleanup.

See [worked answers](answers-and-explanations.md).