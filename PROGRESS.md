# Curriculum Progress

## Repository-wide expansion — 28 chapters

All 28 chapters now have a published, structured learning pack on `main`. Each chapter includes:
- A chapter guide with prerequisites, measurable outcomes, topic index and study sequence.
- Expanded theory and internal-working notes, with language guarantees separated from CPython/runtime details where relevant.
- A concept-flow diagram.
- Progressive examples (beginner, intermediate and advanced) or, for packaging-specific material, runnable workflow/configuration examples.
- A question bank covering beginner, intermediate, advanced, output-prediction and scenario-based reasoning, with worked explanations.
- Exercises and a solution guide.
- A chapter project/lab and interview preparation.

Chapters 02–07 retain separate difficulty/output/scenario question files. Chapters 01 and 08–28 use a consolidated, sectioned `questions/README.md` plus a separate worked-answer file. This is explicitly allowed by `CHAPTER-STANDARD.md`.

## Validation and quality status

<badge>Expanded — validation in progress</badge>

The repository now includes:
- `scripts/validate_examples.py`: compiles and executes all chapter example scripts in isolated temporary working directories.
- `.github/workflows/python-validation.yml`: runs the validator with Python 3.12 on pushes, pull requests and manual dispatch.

**Not yet certified complete:** the automated workflow has been added, but a successful GitHub Actions run has not yet been confirmed. Some solution guides explain the approach and provide representative worked solutions rather than exhaustive implementations for every exercise. A final editorial pass and expected-output verification are also outstanding.

Remaining quality gates:
- [ ] Confirm the GitHub Actions validation run passes on Python 3.12.
- [ ] Fix any examples that fail syntax or execution checks.
- [ ] Expand every exercise solution guide to a complete worked implementation where a prompt requires code.
- [ ] Verify expected outputs, commands and cross-chapter links.
- [ ] Review technical depth, terminology and version notes against the official Python 3.12 documentation.
- [ ] Mark chapters complete only after the above checks pass.

## Structure cleanup

The accidental nested duplicate chapter paths previously found under Chapters 02–03 have been removed and the current tree audit reports no such nested paths.

## Scope

This repository remains Python language and general-purpose Python engineering focused. AI, machine learning, data science and web/backend frameworks are intentionally excluded and belong in separate learning tracks.
