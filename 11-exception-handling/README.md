# Chapter 11 — Exception Handling

## Purpose
Build a rigorous understanding of exception handling and apply it to maintainable Python software.

## Prerequisites
Chapters 01–10; functions and modules. Baseline: Python 3.12+ unless a topic documents another minimum version.

## Measurable learning outcomes
- Define error contracts
- preserve causal context
- place recovery boundaries
- guarantee cleanup and test failures.

## Ordered topic index
1. Exception hierarchy
2. propagation
3. try/except/else/finally
4. raise/chaining
5. custom exceptions
6. assertions
7. ExceptionGroup/except*.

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
