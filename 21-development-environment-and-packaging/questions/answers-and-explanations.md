# Development and Packaging — Questions and Worked Answers

## Beginner
1. **venv:** creates an isolated Python environment for a project.
2. **pip:** installs Python distributions and resolves declared dependencies.
3. **pyproject.toml:** central project/build configuration and metadata.

## Intermediate
4. **Wheel vs sdist:** wheel is a built installable artifact; sdist contains source/build metadata.
5. **Project vs distribution vs import package:** development project produces a distribution; installed import names may differ from distribution names.
6. **Editable install:** exposes source during development using backend-specific behavior.
7. **Pinning:** improves repeatability but does not alone guarantee hermetic builds.

## Advanced
8. **Build frontend/backend:** frontend orchestrates build; backend creates artifacts.
9. **Dependency groups:** separate runtime requirements from development/test tools.
10. **Supply-chain security:** minimize dependencies, verify provenance and update deliberately.

## Worked solution
Create a venv, install the project in editable mode for development, build wheel and sdist, then install the wheel in a clean environment and run tests there.

## Exercises
Create a pyproject.toml; add console entry point; build wheel/sdist; inspect metadata; test clean install; document lock/pinning policy.