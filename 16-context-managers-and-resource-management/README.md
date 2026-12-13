# Chapter 16 — Context Managers and Resource Management

## Purpose
Build a rigorous understanding of context managers and resource management and apply it to maintainable Python software.

## Prerequisites
Chapters 11–14; exceptions, files and protocols. Baseline: Python 3.12+ unless a topic documents another minimum version.

## Measurable learning outcomes
- Manage resource lifetime
- implement sync/async managers
- test cleanup and partial acquisition
- avoid accidental suppression.

## Ordered topic index
1. with protocol
2. __enter__/__exit__
3. contextlib
4. ExitStack
5. async context managers
6. cleanup and exception suppression.

## Study sequence
1. Read [theory](theory.md) and annotate behavior, edge cases and version notes.
2. Review [internal working](internal-working.md), distinguishing language guarantees from implementation details.
3. Run and modify the beginner, intermediate and advanced examples.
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
