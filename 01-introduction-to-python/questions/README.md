# Introduction to Python — Complete Question Bank

## Beginner
1. What is Python and what does an implementation do?
2. Compare CPython and the Python language specification.
3. What is the REPL?
4. Why is indentation significant?
5. What is a docstring?
6. What does the main guard do?

## Intermediate
1. Compare running a file and running a module with python -m.
2. Explain source encoding and the UTF-8 default for Python source.
3. What happens at a high level when CPython executes a source file?
4. Why should import-time code avoid side effects?
5. How do command-line arguments reach a script?

## Advanced
1. Explain why CPython bytecode is not a stable language contract.
2. Describe the difference between syntax, semantics and implementation.
3. Design a minimal package entry point that supports both import and execution.
4. Explain virtual environment purpose and interpreter selection.
5. Diagnose a PATH/interpreter mismatch.

## Output prediction
Given a script with a main guard, predict which statements run when imported and when executed directly.

## Scenario
A script works in an IDE but fails in a terminal because a different interpreter is selected. Identify how to inspect sys.executable and interpreter versions.

See [worked answers](answers-and-explanations.md).