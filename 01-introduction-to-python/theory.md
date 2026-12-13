# Chapter 01 — Theory

## 1. What is Python?

Python is a high-level, general-purpose programming language. Its design emphasizes readable syntax, clear expression of ideas and a large standard library. It supports procedural, object-oriented and functional programming styles.

Python source code is written according to the language specification. A Python implementation is the software that executes that language. **CPython** is the most widely used implementation; PyPy is another implementation with a JIT compiler. Implementation details must not automatically be treated as language guarantees.

## 2. Design philosophy

The language favors readability and explicit, maintainable code. The interactive prompt can expose the Zen of Python:

```python
import this
```

The Zen is guidance, not a formal grammar or a substitute for understanding the language reference.

## 3. Installing and checking Python

Install a current supported Python release from the official downloads page or your operating system's package manager. During setup, ensure the interpreter can be found from the terminal.

Check the version:

```bash
python --version
```

Some systems use `python3`; Windows commonly provides the `py` launcher. If a command is not found, verify the installation and PATH configuration rather than assuming Python is absent.

## 4. The REPL

REPL means Read-Evaluate-Print Loop. It reads an expression or statement, evaluates it, displays a result when appropriate, and waits for more input.

```pycon
>>> 2 + 3
5
>>> message = "Hello"
>>> print(message)
Hello
```

The REPL is useful for experimentation. A multi-line program should generally be saved in a source file so it can be rerun and version-controlled.

## 5. Python source files

Python source files conventionally use the `.py` extension.

Create `hello.py`:

```python
print("Hello, Python!")
```

Run it:

```bash
python hello.py
```

The exact launcher command varies by operating system and installation. Run commands from the directory containing the file, or provide its path.

## 6. Syntax and indentation

Python uses indentation to group statements into suites (blocks). Four spaces per indentation level is the conventional style.

```python
temperature = 28

if temperature > 25:
    print("It is warm.")
    print("Stay hydrated.")

print("This line is outside the if block.")
```

A colon introduces a suite after constructs such as `if`, `for`, `while`, `def` and `class`. Inconsistent indentation can produce an `IndentationError` or change the structure of a program.

## 7. Comments and docstrings

A comment begins with `#` and is ignored by Python's parser as executable code.

```python
# Convert minutes to seconds.
seconds = 5 * 60
```

A docstring is a string literal placed as the first statement in a module, function, class or method. Tools can inspect it through the object's `__doc__` attribute.

```python
def greet(name: str) -> str:
    """Return a greeting for name."""
    return f"Hello, {name}!"
```

Use comments to explain intent or non-obvious decisions; avoid comments that merely repeat the code.

## 8. Keywords and identifiers

Keywords have special syntactic meaning and cannot be used as ordinary identifiers. Inspect the current interpreter's keyword list:

```python
import keyword

print(keyword.kwlist)
```

Identifiers name variables, functions, classes and other objects. Names are case-sensitive. Prefer descriptive `snake_case` names for variables and functions, and `PascalCase` for classes.

## 9. Modules and the main guard

A module is a unit of Python code that can be imported. When a source file is run as the top-level program, its `__name__` is set to `"__main__"`. When imported under its module name, `__name__` is normally that module's name.

```python
def main() -> None:
    print("Program entry point")

if __name__ == "__main__":
    main()
```

The guard lets a file provide reusable definitions while keeping script-specific behavior from running automatically on import.

## 10. High-level execution model

At a high level, an implementation reads Python source, parses and compiles it, then executes it according to Python's semantics. CPython commonly compiles source to code objects containing bytecode, which its evaluation machinery executes. Other implementations may use different strategies.

Do not assume that every implementation uses CPython bytecode or has identical internal memory behavior.

## Common mistakes

- Confusing Python the language with CPython the implementation.
- Mixing tabs and spaces or using inconsistent indentation.
- Naming a file after a standard-library module (for example, `random.py`), which can interfere with imports.
- Expecting a script to run from a directory different from the one used in the command.
- Putting import-time side effects outside a main guard when they should only occur during direct execution.

## Further reading

- [The Python Tutorial](https://docs.python.org/3/tutorial/)
- [Language reference: Introduction](https://docs.python.org/3/reference/introduction.html)
- [Python command-line and environment](https://docs.python.org/3/using/cmdline.html)
- [PEP 8](https://peps.python.org/pep-0008/)
- [PEP 20](https://peps.python.org/pep-0020/)
