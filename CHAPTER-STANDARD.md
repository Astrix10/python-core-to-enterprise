# Chapter Authoring Standard

Every chapter should teach a coherent subject from first principles to practical use. Do not create empty folders merely to imply progress.

## Required structure

```text
chapter-XX-topic/
├── README.md
├── theory.md
├── internal-working.md
├── diagrams/
├── examples/
│   ├── beginner/
│   ├── intermediate/
│   └── advanced/
├── exercises/
│   ├── questions.md
│   └── solutions/
├── questions/
│   ├── README.md (consolidated levels are acceptable)
│   ├── beginner.md (or included in README.md)
│   ├── intermediate.md (or included in README.md)
│   ├── advanced.md (or included in README.md)
│   ├── output-based.md (or included in README.md)
│   ├── scenario-based.md (or included in README.md)
│   └── answers-and-explanations.md
├── projects/
└── interview-preparation.md
```

## Content expectations

### README.md
- Purpose, prerequisites, measurable outcomes and ordered topic index
- Estimated study sequence, runnable commands and links
- Completion checklist

### theory.md
- Beginner-to-advanced explanation, terminology, syntax and behavior
- Examples, edge cases, common mistakes and version notes
- Separate language guarantees from implementation details

### internal-working.md
- Explain mechanics where relevant
- Label CPython/implementation-specific behavior
- Avoid unsupported claims; cite official docs/PEPs

### examples/
- Runnable, focused examples at beginner/intermediate/advanced levels
- Descriptive filenames and expected output where useful
- Standard-library-only unless essential

### exercises/ and solutions/
- Guided → independent → challenging problems
- Inputs, outputs, constraints and edge cases
- Worked solutions with reasoning and trade-offs; do not place solutions beside prompts

### questions/
- Beginner, intermediate, advanced, output-prediction and scenario-based questions
- Clear worked explanations; avoid repetitive fact checks
- Either separate level files or one clearly sectioned README.md

### projects/
- Requirements, acceptance criteria, milestones and testing expectations
- Encourage modularity, typing, documentation and maintainable design

### interview-preparation.md
- Concise interview-ready explanations, follow-ups and coding prompts
- Cover trade-offs and common misconceptions

## Code quality baseline
- Python 3.12+ unless explicitly versioned otherwise
- PEP 8 and useful type hints
- Standard library only unless justified
- Non-trivial examples include tests
- Commands work from repository root or document their working directory
- Never commit secrets, local environments, caches or generated artifacts

## Validation
Run `python scripts/validate_examples.py` from repository root. The GitHub Actions workflow runs the same compile-and-execute check for all chapter examples on Python 3.12.

## Review checklist
- [ ] Outcomes are measurable and concepts accurate
- [ ] Version requirements are explicit
- [ ] Beginner/intermediate/advanced examples execute
- [ ] Exercises have complete worked solutions
- [ ] Question levels and answers are substantive
- [ ] Internals correctly label implementation-specific behavior
- [ ] Official references are linked
- [ ] No out-of-scope AI, ML, data-science or framework track
