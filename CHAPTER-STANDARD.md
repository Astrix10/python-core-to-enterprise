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
│   ├── beginner.md
│   ├── intermediate.md
│   ├── advanced.md
│   ├── output-based.md
│   ├── scenario-based.md
│   └── answers-and-explanations.md
├── projects/
└── interview-preparation.md
```

## Content expectations

### README.md
- Chapter purpose, prerequisites and measurable learning outcomes
- Ordered topic index and estimated study sequence
- Setup/run instructions and links to chapter resources
- Completion checklist

### theory.md
- Explain concepts in a beginner-to-advanced progression
- Define terminology before using it
- Include syntax, behavior, examples, edge cases and common mistakes
- Distinguish language guarantees from implementation details
- Add version notes for features that are not available in all supported versions

### internal-working.md
- Explain implementation mechanics when relevant
- Identify whether behavior is specified by Python or specific to CPython
- Avoid unsupported claims about memory layout, execution or performance
- Link to official documentation or relevant PEPs

### examples/
- Keep examples runnable and focused
- Prefer descriptive filenames and include expected output where useful
- Include comments for non-obvious behavior
- Avoid unnecessary third-party dependencies

### exercises/ and solutions/
- Exercises must state the problem, input/output expectations and constraints
- Order tasks from guided to independent and challenging
- Solutions must explain the approach and important trade-offs
- Do not reveal a solution beside the exercise prompt

### questions/
- Include conceptual, practical, output-prediction and scenario questions
- Provide clear explanations in the answer file
- Avoid duplicate questions that test the same fact without adding depth

### projects/
- Include requirements, acceptance criteria and suggested milestones
- Encourage modularity, tests, typing and documentation as appropriate

### interview-preparation.md
- Include concise interview-ready explanations
- Add follow-up questions and practical coding prompts
- Cover trade-offs and common misconceptions

## Code quality baseline

- Target Python 3.12+ unless the chapter explicitly documents another version.
- Use standard-library-only examples unless a dependency is essential.
- Follow PEP 8; use type hints where they improve clarity.
- Include tests for non-trivial reusable examples.
- Ensure commands work from the repository root or clearly document the working directory.
- Never commit secrets, local environments, caches or generated artifacts.

## Chapter review checklist

- [ ] Learning outcomes are measurable.
- [ ] Concepts are accurate and ordered.
- [ ] Version requirements are explicit.
- [ ] Examples execute as documented.
- [ ] Exercises have constraints and expected behavior.
- [ ] Solutions explain reasoning.
- [ ] Question banks cover multiple difficulty levels.
- [ ] Internal details are correctly labelled as language-level or implementation-specific.
- [ ] Official references are linked.
- [ ] No out-of-scope AI, data-science or framework track has been introduced.
