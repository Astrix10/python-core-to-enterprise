# Modules, Packages and Imports — Interview Preparation

**Core explanation:** Modules provide namespaces and are cached in sys.modules. Import executes module-level code on first load. Packages organize related modules; finders locate module specs and loaders execute them. Circular imports arise when modules depend on each other during initialization.

**Follow-ups:** import vs from-import; __main__; sys.path; namespace packages; importlib.reload; side effects; circular dependency refactoring.

**Coding prompts:** design a package with CLI and library entry points; diagnose a circular import; test import safety in a subprocess.

**Evaluation:** dependency direction, import safety, packaging correctness, test isolation and maintainability.