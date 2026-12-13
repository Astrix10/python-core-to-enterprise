# Chapter 03 — Operators and Expressions — Internal Working

## Semantic model
Expression evaluation follows language-defined precedence and associativity. and/or short-circuit and return one operand, not necessarily bool. Rich comparisons can dispatch to special methods. Bitwise operators are distinct from boolean operators. Avoid hiding side effects in complex expressions.

## How to investigate
1. Reduce the behavior to a minimal reproducible example.
2. Inspect values with repr(), type() and carefully scoped id() calls where relevant.
3. Read the language reference before assuming a CPython detail is universal.
4. Benchmark only after correctness is established.

## Portability boundary
The Python language reference defines observable language behavior. Details such as object layout, reference counting, allocator behavior and bytecode instructions may be specific to CPython and can change between releases. Treat them as implementation notes, not application contracts.

## Official references
- [Python data model](https://docs.python.org/3/reference/datamodel.html)
- [Expressions](https://docs.python.org/3/reference/expressions.html)
- [Execution model](https://docs.python.org/3/reference/executionmodel.html)
- [CPython internals documentation](https://docs.python.org/3/c-api/)