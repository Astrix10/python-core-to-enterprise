# Internal Working — Conditional Statements and Control Flow

Conditions use truth-value testing. Python calls `__bool__()` when supplied; otherwise it may use `__len__()`. If neither is defined, an instance is true by default. Empty built-in containers and numeric zero are false.

An if/elif chain checks conditions in order and executes the first matching suite. Structural pattern matching (`match`/`case`) arrived in Python 3.10 and supports literal, sequence, mapping, class, OR and capture patterns. A guard is evaluated only after its pattern matches. Patterns can bind names.

A loop's else suite runs on normal exhaustion and is skipped when the loop exits through `break`.

References: [Compound statements](https://docs.python.org/3/reference/compound_stmts.html), [PEP 634](https://peps.python.org/pep-0634/).