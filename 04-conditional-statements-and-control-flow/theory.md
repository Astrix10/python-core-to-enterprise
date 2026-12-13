# Chapter 04 — Conditional Statements and Control Flow

## Truth-value testing
Conditions use truthiness. __bool__ is used when defined; otherwise __len__ may define falsity; otherwise instances are true. Common falsy values include False, None, zero and empty collections.

## Branching
if executes a suite when its condition is true. elif checks another condition only when prior branches fail. else handles the remaining case. Order range checks carefully and prefer guard clauses for invalid cases.

## Conditional expressions
Use `value_if_true if condition else value_if_false` for a simple expression-level choice. Complex branching belongs in statements.

## Structural pattern matching
match/case (Python 3.10+) supports literal, sequence, mapping, class, OR and capture patterns. Guards add a condition after a pattern succeeds. Patterns may bind names.

## Loop control
break exits the nearest loop; continue skips to its next iteration; pass is a no-op statement. A loop else suite runs only if no break exits the loop.

## Example
```python
command = ("move", 3, 4)
match command:
    case ("move", x, y) if x >= 0 and y >= 0:
        print("move", x, y)
    case _:
        print("invalid")
```
Output: `move 3 4`.

Further reading: [Compound statements](https://docs.python.org/3/reference/compound_stmts.html), [PEP 634](https://peps.python.org/pep-0634/).