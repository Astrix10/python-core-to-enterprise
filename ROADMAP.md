# Python Core to Advanced — Detailed Roadmap

This roadmap is intentionally limited to the Python language, its standard library, and general-purpose Python software engineering. Framework and domain tracks are out of scope.

## Phase 1 — Foundations

### 01. Introduction to Python
- What Python is; design philosophy and language implementations
- Installing Python; interpreter, REPL and script execution
- Source files, running modules, command-line arguments
- Syntax, indentation, comments, docstrings, keywords and identifiers
- Execution model overview; `__name__ == "__main__"`

### 02. Variables, Types and Object References
- Names, assignment and name binding
- Dynamic and strong typing
- Integers, floats, complex numbers, booleans and None
- Conversion, constructors, `type()`, `isinstance()`
- Identity, equality, references, mutability and immutability
- Multiple assignment, unpacking and naming conventions

### 03. Operators and Expressions
- Arithmetic, comparison, logical and assignment operators
- Bitwise, membership and identity operators
- Precedence, associativity and evaluation order
- Truth-value testing and short-circuit evaluation
- Conditional expressions and assignment expressions
- Operator overloading concepts

### 04. Conditional Statements and Control Flow
- if / elif / else and nested conditions
- Truthy and falsy values
- Conditional expressions
- Structural pattern matching: match / case
- break, continue and pass
- Loop else clauses; common control-flow errors

### 05. Loops and Iteration
- for and while loops; nested loops
- range and sequence iteration
- enumerate, zip, reversed and sorted
- Iterating over mappings and sets
- Loop control, termination and iteration patterns

### 06. Strings and Text Processing
- String literals, indexing, slicing and immutability
- Common string methods and formatting
- f-strings and format specifications
- Escape sequences, Unicode and encodings
- bytes and bytearray
- Regular expressions with re

### 07. Built-in Data Structures
- Lists, tuples, sets and dictionaries
- Creation, access, update, deletion and iteration
- Slicing, unpacking and nested structures
- Comprehensions overview
- Sorting, keys and custom sort functions
- Copying: assignment, shallow copy and deep copy
- Membership and operation complexity

## Phase 2 — Core programming

### 08. Functions
- Defining and calling functions; return values
- Positional, keyword, default and variadic arguments
- Positional-only and keyword-only parameters
- Scope, namespaces and LEGB
- global and nonlocal
- Recursion, lambda and function annotations
- First-class functions, nested functions and closures
- Docstrings and function design

### 09. Comprehensions and Functional Programming
- List, set and dictionary comprehensions
- Generator expressions
- map, filter, any, all and functools.reduce
- Lambda expressions and higher-order functions
- Pure functions, side effects and composition
- Readability and performance trade-offs

### 10. Modules, Packages and Imports
- Creating and importing modules
- import / from / aliases
- Packages, __init__.py and subpackages
- Absolute and relative imports
- sys.path, module search and import caching
- Circular imports and namespace packages
- __all__, dynamic imports and project organization

### 11. Exception Handling
- Syntax errors and runtime exceptions
- Exception hierarchy and matching
- try / except / else / finally
- raise, custom exceptions and chaining
- Assertions and exception propagation
- Cleanup and exception-handling design

### 12. File Handling and Serialization
- File objects, modes, reading and writing
- Context-managed file access
- pathlib, directories and filesystem operations
- Text encodings and binary files
- JSON, CSV and pickle (including trust/security limitations)
- Temporary files and ZIP archives

### 13. Object-Oriented Programming
- Classes, instances, attributes and methods
- Instance, class and static methods
- Constructors, initialization and object creation
- Encapsulation, abstraction and polymorphism
- Inheritance, overriding, super and multiple inheritance
- Composition vs inheritance
- Properties, descriptors overview and dunder methods
- Operator overloading, ABCs, dataclasses, enums and mixins
- Applying SOLID principles in Python

## Phase 3 — Advanced language features

### 14. Iterators and Generators
- Iterable and iterator protocols
- iter and next; StopIteration
- Custom iterator classes
- Generator functions, yield and yield from
- Generator expressions and lazy evaluation
- Infinite generators, pipelines and memory trade-offs

### 15. Decorators and Closures
- Functions as objects; nested functions and closures
- Free variables and lexical scope
- Function decorators and decorator factories
- Arguments, return values and stacked decorators
- functools.wraps and metadata
- Class decorators, callable objects and partial application

### 16. Context Managers and Resource Management
- with statement and context manager protocol
- __enter__ and __exit__
- Implementing custom context managers
- contextlib.contextmanager and ExitStack
- Exception suppression and deterministic cleanup

### 17. Type Hints and Modern Python
- Built-in annotations and typing module
- Union, Optional, Literal and type aliases
- Generics, TypeVar and generic classes
- Callable, Protocol and structural subtyping
- TypedDict, NewType and dataclasses
- Static checking vs runtime behavior
- Version-aware modern syntax

### 18. Python Internals and Language Mechanics
- Python execution model and CPython overview
- Bytecode and dis module
- Namespaces, frames and object model
- References, reference counting and cyclic garbage collection
- Memory allocation and object layout concepts
- Descriptors, attribute lookup and properties
- MRO, C3 linearization, __new__ and __init__
- Metaclasses, introspection and reflection
- GIL and implementation/version-specific behavior

## Phase 4 — Professional Python

### 19. Python Standard Library
- collections, itertools, functools and operator
- math, statistics, decimal and fractions
- datetime, time, random and uuid
- pathlib, os, sys and shutil
- subprocess, argparse and logging
- json, csv, re, sqlite3, enum and dataclasses

### 20. Testing, Debugging and Code Quality
- Test design, unittest and pytest
- Fixtures, parameterization and mocking
- Unit, integration and regression testing
- Test-driven development and coverage
- pdb and IDE debugging
- Logging, tracebacks and diagnostics
- Formatting, linting, static analysis and refactoring

### 21. Development Environment and Packaging
- Interpreter/version management concepts
- venv and pip
- Dependency pinning and requirements files
- pyproject.toml and project metadata
- Build backends, wheels and source distributions
- src layout, package structure and CLI entry points
- Versioning, publishing and reproducible environments

### 22. Concurrency and Parallelism
- Concurrency vs parallelism; I/O-bound vs CPU-bound work
- Threading, thread lifecycle and shared state
- Locks, events, conditions, queues and semaphores
- Race conditions and deadlocks
- Multiprocessing and inter-process communication
- Executors, futures and pools
- GIL implications and free-threaded builds

### 23. Asynchronous Python
- Blocking and non-blocking I/O
- Coroutines, async and await
- Event loop, tasks and futures
- asyncio scheduling and structured concurrency
- gather, TaskGroup and cancellation
- Async context managers and iterators
- Queues, synchronization, timeouts and error handling

### 24. Performance, Security and Engineering Practices
- Complexity and algorithmic cost
- timeit, cProfile and profiling methodology
- Memory profiling and allocation awareness
- Caching, generators and data structure selection
- Secure input handling and path operations
- Serialization risks, secrets and dependency hygiene
- Benchmarking and evidence-based optimization

## Phase 5 — Problem solving and mastery

### 25. Data Structures and Algorithms with Python
- Complexity analysis
- Arrays, strings and hash-based structures
- Stacks, queues and linked lists
- Searching and sorting
- Recursion and backtracking
- Trees, heaps and graphs
- Greedy algorithms and dynamic programming
- Python-specific implementation trade-offs

### 26. Design Principles and Patterns
- Pythonic style, PEP 8 and Zen of Python
- Clean code, DRY, KISS and YAGNI
- SOLID and dependency inversion
- Composition and dependency injection
- Factory, Strategy, Observer, Adapter and Decorator
- Repository pattern and architectural boundaries
- Maintainability and testability

### 27. Python Projects and Capstones
- Beginner: calculator, guessing game, text analyzer
- Intermediate: contact manager, expense tracker, file organizer
- Advanced: CLI task manager, log analyzer, reusable package
- Expert: concurrent file processor, cache, plugin system
- Capstone: documented, typed, tested and packaged CLI application

### 28. Python Interview Preparation
- Core syntax, types, collections and operators
- Functions, scope, OOP and exceptions
- Iterators, generators, decorators and context managers
- Internals, memory, imports and GIL
- Testing, typing, packaging and standard library
- Threading, multiprocessing and asyncio
- Output prediction, debugging and scenario questions
- Coding exercises and senior-level trade-off discussions

## Completion criteria

A chapter is complete only when its theory, examples, exercises, worked solutions, question bank and review material have been authored and checked. See [CHAPTER-STANDARD.md](CHAPTER-STANDARD.md).
