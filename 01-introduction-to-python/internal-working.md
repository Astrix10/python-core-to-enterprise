# Chapter 01 — Internal Working

## Language vs implementation

The Python language defines syntax and observable semantics. An implementation is a concrete runtime that provides those semantics.

- **CPython:** the reference implementation, primarily implemented in C.
- **PyPy:** an alternative implementation that includes a tracing JIT.
- Other implementations and embedded runtimes may make different engineering choices.

When learning internals, label a statement as either a language-level behavior or an implementation detail.

## From source to execution in CPython

A simplified CPython path is:

1. Source text is decoded.
2. The tokenizer and parser recognize the program's structure.
3. The compiler produces code objects.
4. Code objects contain instructions and metadata.
5. The evaluation machinery executes those instructions.

This is a conceptual overview. Exact compilation, caching and execution details can change between CPython releases.

## Inspecting bytecode

The standard-library `dis` module can disassemble code objects:

```python
import dis

def add(left: int, right: int) -> int:
    return left + right

dis.dis(add)
```

The displayed instructions are implementation- and version-dependent. Do not memorize a particular opcode sequence as a language guarantee.

## Module execution

A module has a namespace. Its top-level statements execute when it is first imported (subject to import caching), or when it is run as the main program. This is why module-level side effects should be used deliberately.

## What this chapter does not claim

- Not every Python implementation compiles to CPython bytecode.
- Bytecode is not a stable cross-version interface.
- The exact memory layout of objects is not specified by the language.
- CPython's internal optimizations may change across versions.

## References

- [Execution model](https://docs.python.org/3/reference/executionmodel.html)
- [CPython bytecode documentation](https://docs.python.org/3/library/dis.html)
- [Python FAQ: implementation details](https://docs.python.org/3/faq/)
