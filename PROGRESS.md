# Curriculum Progress

## Repository-wide expansion — all 28 chapters

All 28 chapters have a structured learning pack published on `main`. Every chapter now includes:
- A chapter guide with prerequisites, measurable outcomes, ordered topics and a study sequence.
- Expanded theory and internal-working notes.
- A concept-flow diagram.
- Progressive beginner, intermediate and advanced examples (Chapter 21 also includes packaging workflow/configuration examples).
- A question bank covering beginner, intermediate, advanced, output-prediction and scenario-based reasoning, with worked explanations.
- Exercises and solution guidance.
- A chapter project/lab and interview preparation.

Chapters 02–07 use separate question-level files. Chapters 01 and 08–28 use a consolidated, sectioned `questions/README.md` plus a separate worked-answer file. Both layouts are supported by `CHAPTER-STANDARD.md`.

## Automated validation

<badge color="success">Python 3.12 validation passed</badge>

- Added `scripts/validate_examples.py` to compile and execute chapter examples in isolated temporary working directories.
- Added `.github/workflows/python-validation.yml` to run validation on pushes, pull requests and manual dispatch.
- Latest verified workflow run: [Python curriculum validation](https://github.com/Astrix10/python-core-to-enterprise/actions/runs/49109584943) — **success**.
- The successful run compiled and executed **110 Python example scripts** under Python 3.12.

## Remaining quality work

The repository-wide structure and example execution checks are in place, but the curriculum should not yet be described as editorially complete. Remaining improvements:
- [ ] Expand every exercise solution guide into a full worked implementation for every coding prompt; some currently provide representative solutions and implementation guidance.
- [ ] Verify expected output blocks against the executed scripts, not only process exit status.
- [ ] Perform a final technical editorial review of every chapter for depth, edge cases, version notes and reference quality.
- [ ] Add focused unit tests for non-trivial reusable examples and labs.
- [ ] Review all cross-chapter links and commands from a clean checkout.

## Structure cleanup

The accidental nested duplicate chapter paths previously found under Chapters 02–03 have been removed. The latest repository tree audit found no remaining copies at those nested paths.

## Scope

This repository remains Python language and general-purpose Python engineering focused. AI, machine learning, data science and web/backend frameworks are intentionally excluded and belong in separate learning tracks.

A chapter should be marked Complete only after the remaining quality gates are reviewed and passed.
