# Modules, Packages and Imports — Exercises

1. Create a module with pure utility functions and an import-safe entry point.
2. Build a package with two submodules and public exports.
3. Add __main__.py and run with python -m.
4. Create and diagnose a circular import, then refactor it.
5. Write tests that import modules in a fresh subprocess.
6. Build a wheel and verify imports from a clean environment.

Constraints: Python 3.12+, no sys.path hacks, minimize import-time side effects.