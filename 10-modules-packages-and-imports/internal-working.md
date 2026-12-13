# Import System Internals

At a high level, finders locate a module specification and loaders create and execute a module. sys.modules caches module objects and supports recursive import processing. importlib exposes supported programmatic interfaces.

Filesystem search and bytecode cache details depend on implementation and environment. Do not rely on import order accidents or mutate sys.modules in normal application logic. Top-level code executes at import time, making side effects a common source of fragile tests.

References: [Import system](https://docs.python.org/3.12/reference/import.html), [importlib](https://docs.python.org/3.12/library/importlib.html), [Packages](https://docs.python.org/3.12/tutorial/modules.html#packages).