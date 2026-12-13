# Chapter 01 — Introduction to Python

## Purpose

Understand what Python is, how to install and run it, and how source code moves through the interpreter. By the end, you should be able to create, run and organize a small Python script.

## Prerequisites

No prior programming experience is required. You need access to a terminal and a supported Python installation.

## Learning outcomes

- Explain Python's design goals and distinguish the language from an implementation.
- Check the installed interpreter and launch the REPL.
- Run a Python source file and a module.
- Recognize Python's indentation-based block syntax.
- Use comments, docstrings and the main-module guard.
- Explain the high-level execution path without confusing CPython details with language guarantees.

## Topics

1. What Python is and its design philosophy
2. Python implementations
3. Installing and checking Python
4. REPL and interactive execution
5. Source files and script execution
6. Syntax, indentation and code blocks
7. Comments, docstrings, keywords and identifiers
8. Modules and the main-module guard
9. High-level execution model

## Environment check

```bash
python --version
python3 --version
```

On Windows, the Python launcher may also be available:

```powershell
py --version
py
```

Start the interactive interpreter with `python` (or `py` on Windows). Exit with `exit()` or the platform's end-of-file shortcut.

## Run an example

From the repository root:

```bash
python 01-introduction-to-python/examples/beginner/hello.py
```

## Study sequence

1. Read [theory](theory.md).
2. Review [internal working](internal-working.md).
3. Run and modify every [example](examples/).
4. Attempt [exercises](exercises/questions.md) before viewing solutions.
5. Test your understanding with [questions](questions/).
6. Review [interview preparation](interview-preparation.md).

## Completion checklist

- [ ] I can explain Python vs CPython.
- [ ] I can run code in the REPL and from a file.
- [ ] I understand indentation and basic syntax.
- [ ] I can explain what a module is and use the main guard.
- [ ] I completed the exercises without copying the solutions.
- [ ] I can explain the high-level execution flow.
