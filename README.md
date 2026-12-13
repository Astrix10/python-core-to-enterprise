# Python Core to Advanced

A structured, hands-on curriculum for mastering **Python as a programming language**, from first principles to advanced language mechanics and professional software engineering practices.

> **Scope:** This repository teaches Python itself. AI, machine learning, data science, web frameworks, and other domain-specific tracks are intentionally maintained separately.

## Learning outcomes

By completing this curriculum, you should be able to:

- Write clear, idiomatic Python programs and understand the language's core semantics.
- Choose appropriate built-in data structures and reason about their behavior and complexity.
- Design modular, object-oriented and functional Python code.
- Use advanced features such as iterators, generators, decorators, descriptors and context managers.
- Understand Python's data model, object lifecycle, imports and implementation-specific internals.
- Build, test, package, debug, profile and maintain professional Python projects.
- Select appropriate concurrency and asynchronous programming models.
- Solve algorithmic problems and explain Python trade-offs in technical interviews.

## Curriculum

| # | Chapter | Main coverage |
|---:|---|---|
| 01 | [Introduction to Python](01-introduction-to-python/README.md) | Setup, interpreter, syntax, execution, scripts and REPL |
| 02 | Variables, Types and Object References | Dynamic typing, names, identity, mutability and conversions |
| 03 | Operators and Expressions | Arithmetic, comparison, logical, bitwise, identity and precedence |
| 04 | Conditional Statements and Control Flow | Conditions, truthiness, match-case and control statements |
| 05 | Loops and Iteration | for, while, range, enumerate, zip and iteration patterns |
| 06 | Strings and Text Processing | Unicode, slicing, formatting, bytes and regular expressions |
| 07 | Built-in Data Structures | Lists, tuples, sets, dictionaries, copying and complexity |
| 08 | Functions | Parameters, arguments, scope, recursion, closures and annotations |
| 09 | Comprehensions and Functional Programming | Comprehensions, generators, map, filter, reduce and pure functions |
| 10 | Modules, Packages and Imports | Import system, package structure, paths and circular imports |
| 11 | Exception Handling | Exception hierarchy, propagation, custom exceptions and cleanup |
| 12 | File Handling and Serialization | Files, pathlib, JSON, CSV, binary data and serialization safety |
| 13 | Object-Oriented Programming | Classes, inheritance, composition, polymorphism, dataclasses and SOLID |
| 14 | Iterators and Generators | Iterator protocol, yield, lazy evaluation and generator pipelines |
| 15 | Decorators and Closures | Function objects, closures, decorator composition and metadata |
| 16 | Context Managers and Resource Management | with, context manager protocol and contextlib |
| 17 | Type Hints and Modern Python | typing, generics, protocols, TypedDict and static checking |
| 18 | Python Internals and Language Mechanics | Data model, bytecode, descriptors, MRO, metaclasses and memory |
| 19 | Python Standard Library | collections, itertools, functools, pathlib, logging and more |
| 20 | Testing, Debugging and Code Quality | unittest, pytest, mocks, debugging, coverage and static analysis |
| 21 | Development Environment and Packaging | venv, pip, pyproject.toml, builds and distribution |
| 22 | Concurrency and Parallelism | Threads, processes, synchronization, executors and GIL considerations |
| 23 | Asynchronous Python | Coroutines, event loops, asyncio, tasks and cancellation |
| 24 | Performance, Security and Engineering Practices | Profiling, benchmarking, memory, secure coding and optimization |
| 25 | Data Structures and Algorithms with Python | Complexity, arrays, hash maps, trees, graphs and dynamic programming |
| 26 | Design Principles and Patterns | Pythonic design, SOLID, composition, patterns and architecture |
| 27 | Python Projects and Capstones | Progressive projects from beginner to expert |
| 28 | Python Interview Preparation | Fundamentals, internals, output questions, scenarios and coding |

See [ROADMAP.md](ROADMAP.md) for the detailed topic breakdown, [CHAPTER-STANDARD.md](CHAPTER-STANDARD.md) for the chapter quality bar, and [PROGRESS.md](PROGRESS.md) for repository-wide expansion and validation status.

## Validate the curriculum

Run `python scripts/validate_examples.py` from the repository root to compile and execute every chapter example in an isolated temporary directory. GitHub Actions runs the same check with Python 3.12 on pushes and pull requests.

## How to study

For each chapter:

1. Read the concepts and note unfamiliar terminology.
2. Run every example locally; do not only read the code.
3. Modify examples and predict the output before execution.
4. Complete exercises without looking at solutions first.
5. Explain the internal behavior and trade-offs in your own words.
6. Attempt the question bank and chapter interview questions.
7. Complete the chapter project or checkpoint before moving on.

## Environment and version policy

- Target **Python 3.12+** for the main learning path unless a chapter explicitly states otherwise.
- Version-specific features must include the minimum Python version.
- Distinguish language-level guarantees from CPython implementation details.
- Use a virtual environment for projects and document reproducible setup commands.
- Prefer the official Python documentation as the authoritative reference.

## Suggested tools

- Interpreter: CPython
- Environment and dependencies: `venv`, `pip`, `pyproject.toml`
- Testing: `pytest` and `unittest`
- Formatting/linting: `ruff`
- Static typing: `mypy` or Pyright
- Debugging/profiling: `pdb`, `cProfile`, `timeit`

## Repository conventions

- Examples should be small, runnable and independently understandable.
- Code should follow PEP 8 and include useful comments where behavior is non-obvious.
- Exercises should state requirements, constraints and expected behavior.
- Solutions should explain the reasoning, not only provide code.
- Avoid presenting CPython behavior as a guarantee for every Python implementation.
- Keep framework-specific and domain-specific learning outside this repository.

## Official references

- [Python documentation](https://docs.python.org/3/)
- [The Python Tutorial](https://docs.python.org/3/tutorial/)
- [Python Language Reference](https://docs.python.org/3/reference/)
- [Python Standard Library](https://docs.python.org/3/library/)
- [Python Packaging User Guide](https://packaging.python.org/)
- [PEP 8 – Style Guide](https://peps.python.org/pep-0008/)
- [PEP 20 – The Zen of Python](https://peps.python.org/pep-0020/)

## Progress

This repository is being built chapter by chapter. See [PROGRESS.md](PROGRESS.md) for an honest implementation status. A listed chapter is not considered complete until its explanations, examples, exercises, solutions and review material are present and checked.
