# Development Environment and Packaging — Advanced Theory

## Environment isolation
Use venv to create project-specific environments. Install dependencies into the active environment and avoid modifying system Python. Record reproducible dependency constraints and separate runtime dependencies from development tools.

## pip and dependency resolution
pip installs distributions from package indexes. Requirements files can pin exact versions for repeatable environments; constraints limit versions without necessarily declaring direct dependencies. Pinning alone does not guarantee reproducible builds if artifacts or platform dependencies change.

## Project metadata
pyproject.toml is the modern project configuration file. It can declare build-system requirements and project metadata/dependencies. Build backends create source distributions and wheels. Understand the distinction between a project, a distribution artifact and an installed import package.

## Packaging and entry points
A wheel is an installable built distribution; an sdist contains source and build metadata. Console scripts expose command entry points. Test both editable installation during development and clean installation from built artifacts.

## Supply-chain hygiene
Use trusted indexes, review dependency provenance, minimize dependencies, update deliberately and avoid committing secrets or local environments. Reproducibility includes Python version, platform, build backend and dependency resolution policy.