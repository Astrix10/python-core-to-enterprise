# Chapter 18 — Python Internals and Language Mechanics

## Purpose
Build a rigorous understanding of python internals and language mechanics and apply it to maintainable Python software.

## Prerequisites
Chapters 01–17; strong core language knowledge. Baseline: Python 3.12+ unless a topic documents another minimum version.

## Measurable learning outcomes
- Explain language vs CPython guarantees
- inspect runtime safely
- reason about descriptors/MRO
- avoid implementation-dependent correctness.

## Ordered topic index
1. Data model
2. execution model
3. descriptors
4. attribute lookup
5. MRO
6. metaclasses
7. object lifecycle
8. GC
9. bytecode
10. introspection.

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
