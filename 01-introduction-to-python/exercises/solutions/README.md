# Chapter 01 — Exercise Solutions

These are reference solutions. Try the exercises independently first.

## Exercise 1

```python
def main() -> None:
    print("Name: Your Name")
    print("Goal: Learn Python from fundamentals to advanced topics")
    print("Reason: Build a strong foundation in programming")


if __name__ == "__main__":
    main()
```

Replace the placeholder with your own details.

## Exercise 2

```python
import platform
import sys

print(f"Python version: {sys.version}")
print(f"Implementation: {platform.python_implementation()}")
print(f"Executable: {sys.executable}")
```

The `sys` module exposes interpreter-related information. The `platform` module reports implementation and platform details.

## Exercise 3

```python
score = 55

if score >= 40:
    print("Pass")
else:
    print("Try again")

print("Evaluation complete")
```

The final print is outside the conditional suite, so it executes regardless of which branch is selected.

## Exercise 4

`greetings.py`:

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"


def main() -> None:
    print(greet("Python learner"))


if __name__ == "__main__":
    main()
```

`use_greetings.py`:

```python
from greetings import greet

print(greet("Ada"))
```

Importing defines the function but does not call `main()`, because `__name__` is not `"__main__"` in the imported module.

## Exercise 5

Expected output:

```text
A
B
C
```

The condition is true, so the indented statement in its suite runs. The final print is outside the suite.

## Exercise 6

```python
temperature = 30

if temperature > 25:
    print("Warm")

print("Done")
```

The `if` header requires a colon. Its suite must be indented consistently. The final print is aligned at the top level.

## Exercise 7

When run directly, the module's `__name__` is `"__main__"`. When imported, it is normally the module's import name (for example, `"greetings"`). The main guard checks this value.

## Exercise 8

A suitable answer: the interpreter reads source, parses it and executes the resulting program according to Python semantics. In CPython, source is compiled to code objects containing bytecode, which the CPython evaluation machinery executes. Bytecode and evaluation internals are CPython implementation details.

## Stretch challenge

```python
def main() -> None:
    name = input("Enter your name: ").strip()

    if not name:
        print("Name cannot be blank.")
        return

    print(f"Hello, {name}!")


if __name__ == "__main__":
    main()
```
