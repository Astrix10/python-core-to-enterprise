# Chapter 01 — Interview Preparation

## 1. What is Python?

Python is a high-level, general-purpose programming language designed for readable and expressive code. It supports multiple programming paradigms and provides a broad standard library.

## 2. Is Python interpreted or compiled?

The answer depends on what level is being discussed. Python defines language semantics, not one mandatory execution strategy. CPython compiles source into code objects containing bytecode and executes them with its runtime. Other implementations may use different strategies.

## 3. What is the difference between Python and CPython?

Python is the language. CPython is its most widely used implementation, primarily written in C. PyPy is another implementation.

## 4. What is the Python REPL?

It is an interactive Read-Evaluate-Print Loop used to execute expressions and statements incrementally.

## 5. Why is indentation important?

Indentation defines statement grouping in suites. It is part of Python's syntax, not merely visual formatting.

## 6. What is a module?

A module is an importable unit of Python code. A source file is commonly used as a module, and importing it initializes its module namespace.

## 7. Why use the main guard?

The guard `if __name__ == "__main__":` separates direct script behavior from reusable definitions. It prevents the guarded entry-point code from running merely because the module is imported.

## 8. What happens when a module is imported?

Python locates the module, initializes it and executes its top-level statements. The imported module is normally cached so subsequent imports reuse it.

## 9. What is bytecode?

In CPython, bytecode is a lower-level instruction representation stored in code objects and executed by the CPython runtime. Its details can vary by version and are not a portable language guarantee.

## 10. How do you identify the interpreter running a program?

Use `sys.executable` for the executable path, `sys.version` for version information and `platform.python_implementation()` for the implementation name.

## Follow-up coding prompt

Write a module with:
- A typed function that returns a greeting.
- A `main()` function that prints an example.
- A main guard.
- A second script that imports the greeting function without triggering the example output.

## Interview advice

Be precise about the distinction between language semantics and CPython implementation details. Explain the behavior first, then give a small example and mention version-specific caveats where relevant.
