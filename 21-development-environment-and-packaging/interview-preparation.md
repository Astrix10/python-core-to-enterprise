# Development and Packaging — Interview Preparation

**Core explanation:** venv isolates dependencies. pyproject.toml declares project/build metadata. A build frontend invokes a backend to produce wheel and source distributions. Test built artifacts in a clean environment because editable installs can hide packaging defects.

**Follow-ups:** wheel vs sdist; build frontend/backend; dependency pinning; editable install; console scripts; distribution vs import package; supply-chain risks.

**Coding prompts:** package a CLI; define metadata and entry points; build and test clean artifacts.

**Evaluation:** reproducibility, artifact correctness, dependency hygiene and environment isolation.