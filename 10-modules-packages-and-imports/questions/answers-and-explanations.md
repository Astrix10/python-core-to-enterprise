# Modules, Packages and Imports — Questions and Worked Answers

## Beginner
1. **Module:** a module is an object with a namespace, commonly loaded from a .py file.
2. **import vs from-import:** import binds a module name; from-import binds selected attributes, which may later diverge from the module attribute if rebound.
3. **Main guard:** code under if __name__ == "__main__" runs when the module is executed as the entry point, not when imported normally.

## Intermediate
4. **sys.modules:** caches loaded module objects for reuse.
5. **Circular import:** modules observe each other during initialization; one may be only partially populated.
6. **Absolute vs relative:** absolute imports name a package from its import root; relative imports navigate within the current package.
7. **Namespace package:** a package may span multiple directories and need not contain __init__.py.

## Advanced
8. **Finder/loader:** finders locate a module spec; loaders create/execute the module.
9. **Import side effects:** module top-level statements execute at import, so keep initialization cheap and safe.
10. **Reload caveat:** existing references to old objects are not automatically replaced by importlib.reload.

## Output-based
A module containing print("loaded") normally prints once when imported repeatedly in the same interpreter because sys.modules caches it.

## Worked design
Move shared contracts into a low-level module, keep domain modules acyclic, and place command execution in main(). Test importability in a fresh interpreter and invoke package commands with python -m.

## Exercises
Create a package with __main__.py; test imports in isolation; remove a circular dependency; verify commands from a clean environment.