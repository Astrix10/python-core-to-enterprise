# Chapter 01 — Answers and Explanations

## Beginner

1. Python is a high-level general-purpose language supporting procedural, object-oriented and functional styles.
2. Python is the language; CPython is one implementation of it.
3. Read-Evaluate-Print Loop.
4. Use `python --version`, `python3 --version` or `py --version`, depending on the platform.
5. `.py`.
6. Indentation groups statements into suites and determines block structure.
7. A colon introduces the suite belonging to the compound statement.
8. Comments are source annotations; docstrings are string literals in documented objects' first-statement positions and are available as documentation metadata.
9. An identifier is a name used for an object or program element.
10. Yes. `value` and `Value` are different identifiers.
11. A module is an importable unit of Python code, commonly a `.py` file.
12. It runs script-entry behavior only when the file is executed as the main program.
13. The module is initialized and its top-level statements execute; subsequent imports normally reuse the cached module.
14. Examples include `pathlib`, `json`, `math` and `collections`.
15. Running code tests understanding and reveals behavior that passive reading may hide.

## Intermediate

1. Direct execution sets `__name__` to `"__main__"`; import initializes the module under its import name.
2. The local file can shadow the standard-library module during import resolution.
3. Syntax errors prevent valid parsing/compilation; exceptions occur when executing valid code and encountering an exceptional condition.
4. It avoids unwanted work and side effects during import.
5. It identifies the executable path of the running interpreter.
6. It reports which implementation is executing the program.
7. Parsing checks and structures source; compilation transforms it into an executable representation.
8. Bytecode is implementation- and version-dependent.
9. A docstring documents a module, class, function or method and can be inspected by tools.
10. Put reusable definitions in the module and guarded script behavior in a `main()` function.

## Advanced

1. The language defines syntax and semantics; implementations provide a runtime that follows those semantics.
2. A simplified CPython path is source decoding, tokenization/parsing, compilation to code objects and execution by the evaluation machinery.
3. A code object stores compiled code and associated metadata such as constants and names.
4. Other implementations may use different execution strategies, and CPython opcodes can change between releases.
5. Imports execute module-level code, so side effects can make tests, reuse and startup behavior unpredictable.
6. REPL is fast for experiments; source files support repeatability, review, testing and version control.
7. Inspect command resolution, executable paths, version output and virtual-environment activation.
8. Record the implementation and exact version, and cite official documentation for the behavior being described.

## Output-based

1. `start`, `inside`, `end` on separate lines.
2. Direct execution prints `module loaded` then `main called`. On import, it prints `module loaded`; the guarded call does not run.
3. `hello`.
4. No. The implementation name depends on the runtime.
5. `B` then `C`.

## Scenario-based

1. Check current working directory, relative paths, command invocation and interpreter.
2. Move the welcome behavior into a function and call it under the main guard.
3. Compare Python version and implementation; bytecode is not stable across versions or implementations.
4. Mixed indentation can cause errors or confusing structure. Adopt four spaces per indentation level.
5. The local file may shadow the standard-library module. Rename it and remove stale cache files if needed.
6. Inspect `sys.executable`, version output and environment activation.
7. Label the behavior as CPython-specific and cite the relevant versioned implementation documentation.
