# Development and Packaging — Complete Question Bank

## Beginner
1. Why use venv?
2. What does pip install?
3. What belongs in pyproject.toml?
4. What is a wheel?
5. What is an sdist?

## Intermediate
1. Compare editable and regular installs.
2. Explain build frontend vs backend.
3. Compare runtime and development dependencies.
4. Why test a built artifact?
5. What does a console entry point provide?

## Advanced
1. Design reproducible dependency policy.
2. Diagnose a package that imports from source but fails after installation.
3. Explain package vs distribution naming.
4. Assess dependency supply-chain risk.
5. Design release verification in a clean environment.

## Output prediction
An editable install may expose source files directly and can hide missing files in a built wheel.

## Scenario
A package works in a developer's venv but fails for users. Build and inspect wheel/sdist and test clean installation.

See [worked answers](answers-and-explanations.md).