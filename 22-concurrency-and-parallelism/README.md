# Chapter 22 — Concurrency and Parallelism

## Purpose
Build a rigorous understanding of concurrency and parallelism and apply it to maintainable Python software.

## Prerequisites
Chapters 08, 11, 16 and 20; functions, exceptions, resource handling and tests. Baseline: Python 3.12+ unless a topic documents another minimum version.

## Measurable learning outcomes
- Choose an execution model
- protect invariants
- bound work
- propagate failures
- measure overhead and runtime assumptions.

## Ordered topic index
1. Threads
2. processes
3. locks
4. queues
5. executors/futures
6. GIL
7. free-threaded builds
8. races
9. deadlocks
10. shutdown.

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
