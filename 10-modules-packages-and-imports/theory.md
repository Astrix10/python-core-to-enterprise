# Modules, Packages and Imports — Advanced Theory

## Modules and namespaces
A module is an object providing a namespace. import binds a module object; from-import binds selected attributes into the current namespace. Module-level statements execute during first import, so imports should not trigger network calls, file writes or process startup.

## Import cache and search
Loaded modules are held in sys.modules. Later imports normally reuse the cached object. The import system consults meta-path finders and loaders; sys.path influences the path-based finder. Do not modify sys.path to conceal an incorrect project layout.

## Packages
A regular package commonly has __init__.py; namespace packages can span locations and omit it. Prefer explicit public APIs and absolute imports for clarity; relative imports are useful within cohesive packages.

## Circular imports
A cycle can expose a partially initialized module because a module enters sys.modules before its execution completes. Break cycles by moving shared contracts to a lower-level module or restructuring dependencies.

## Execution
Use python -m package.module for package-aware execution. The __main__ guard keeps script behavior out of import.