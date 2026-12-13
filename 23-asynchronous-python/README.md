# Chapter 23 — Asynchronous Python

## Purpose
Build a rigorous understanding of asynchronous python and apply it to maintainable Python software.

## Prerequisites
Chapters 14, 16 and 22; iterators, resource lifetime and concurrency. Baseline: Python 3.12+ unless a topic documents another minimum version.

## Measurable learning outcomes
- Build structured async workflows
- avoid blocking the loop
- manage cancellation/timeouts
- apply backpressure and test shutdown.

## Ordered topic index
1. Coroutines
2. awaitables
3. event loop
4. tasks
5. TaskGroup
6. cancellation
7. timeouts
8. queues
9. synchronization
10. async context managers.

## Study sequence
1. Read [theory](theory.md) and annotate behavior, edge cases and version notes.
2. Review [internal working](internal-working.md), distinguishing language guarantees from implementation details.
3. Run and modify the advanced example and other graded examples.
4. Attempt the [question bank](questions/README.md) before reading worked explanations.
5. Complete [exercises](exercises/questions.md) independently, then review [solutions](exercises/solutions/README.md).
6. Complete the [chapter lab](projects/chapter-lab.md).
7. Rehearse [interview preparation](interview-preparation.md).

## Completion checklist
- [ ] Explain each topic without notes.
- [ ] Run and modify all examples.
- [ ] Pass tests for normal, empty, boundary and invalid inputs.
- [ ] Complete each question level and explain the answers.
- [ ] Complete the lab with tests and documentation.
- [ ] Explain trade-offs and implementation/version constraints.
