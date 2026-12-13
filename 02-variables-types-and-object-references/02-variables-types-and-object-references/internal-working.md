# Chapter 02 — Variables, Types and Object References — Internal Working

## Semantic model
Assignment binds names, not storage slots. Shallow copies duplicate an outer container but retain nested references. id() exposes identity during an object's lifetime, not a portable memory address. CPython may cache/intern objects; never rely on that for correctness. bool is a subtype of int. Binary float cannot exactly represent every decimal fraction.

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