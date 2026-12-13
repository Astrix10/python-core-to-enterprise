# Chapter 01 — Exercises

Attempt each exercise before opening the corresponding solution. Run your programs from the repository root unless otherwise stated.

## Exercise 1 — First script

Create `first_program.py` that prints your name, the Python learning goal you have chosen and one sentence about why you are learning Python.

**Acceptance criteria:** the program runs from the terminal and prints three clearly labelled lines.

## Exercise 2 — Environment report

Write a script that prints:
- Python version (`sys.version`)
- Implementation name (`platform.python_implementation()`)
- Executable path (`sys.executable`)

**Acceptance criteria:** import only standard-library modules and use readable labels.

## Exercise 3 — Indentation practice

Write a program that stores an integer in `score`. Print "Pass" when it is at least 40; otherwise print "Try again". Then print "Evaluation complete" regardless of the result.

**Acceptance criteria:** the final line must always print. Use correct indentation.

## Exercise 4 — Reusable module

Create a module containing a function `greet(name)` that returns a greeting. Add a main guard so the example greeting prints only when the module is run directly. Import the function from a second file and call it.

**Acceptance criteria:** importing the module must not print the example greeting.

## Exercise 5 — Predict before running

Without executing the program, write down the output and explain why:

```python
print("A")
if True:
    print("B")
print("C")
```

Then run it and compare your prediction.

## Exercise 6 — Diagnose a syntax problem

Correct the indentation and syntax in this program:

```python
temperature = 30
if temperature > 25
print("Warm")
  print("Done")
```

Explain each error you fixed.

## Exercise 7 — Script vs import

Create a module with a function and a main guard. Run it directly, then import it from another file. Record the values of `__name__` in both cases.

**Acceptance criteria:** explain why the values differ.

## Exercise 8 — Explain the execution path

In your own words, describe the high-level steps from a `.py` source file to program execution. Identify which details in your explanation are specific to CPython.

## Stretch challenge

Create a small command-line greeting script that accepts a name from `input()`, validates that it is not blank, and prints a greeting. Keep the input logic inside `main()`.
