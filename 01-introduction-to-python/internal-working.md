# Introduction — Interpreter and Execution Model

Python source is parsed according to the language grammar. Implementations may compile source to an intermediate form and execute it using their own runtime. CPython commonly compiles source to bytecode and evaluates it in its virtual machine; this is an implementation description, not a promise that every Python implementation uses bytecode.

A module has a namespace and an execution context. When run as the program entry point, its __name__ is "__main__"; when imported, its name is normally the qualified module name. The main guard uses this distinction to keep command-line behavior from running during import.

The interpreter executable, environment and import path affect which code is executed. Inspect sys.executable, sys.version and sys.path when diagnosing environment mismatches.

References: [Execution model](https://docs.python.org/3.12/reference/executionmodel.html), [Python command line](https://docs.python.org/3.12/using/cmdline.html), [import system](https://docs.python.org/3.12/reference/import.html).