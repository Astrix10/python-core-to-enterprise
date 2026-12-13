# Answers and Explanations — Operators and Expressions

1. True division returns a quotient; floor division rounds down toward negative infinity.
2. Modulo follows floor division: `a == (a // b) * b + (a % b)` for nonzero b.
3. Chained comparisons compare adjacent operands and evaluate middle operands once.
4. Truthiness is the condition protocol used by if/while and boolean operators.
5. `and` returns the first falsy operand or the final operand; `or` returns the first truthy operand or the final operand.
6. `and` short-circuits; `&` performs bitwise AND (or dispatches to overloaded methods) and evaluates both operands.
7. Membership checks whether a value occurs in a container/iterable according to its membership semantics.
8. Use identity for singleton checks such as None; use equality for ordinary values.
9. `-7 // 2 == -4` because floor division rounds toward negative infinity, not toward zero.
10. In `items and items[0]`, the index is evaluated only when items is truthy.
11. Short-circuiting skips evaluation of the unnecessary operand; this includes function calls and side effects.
12. Parentheses make intended grouping explicit; associativity determines grouping among operators at the same precedence.
13. Rich comparisons may dispatch to methods such as `__lt__`, `__eq__` and reflected behavior.
14. `NotImplemented` allows Python to try the other operand's reflected operation or report unsupported comparison/operation.
15. For the output exercise, the first line is `3.5 3 -4 1`; mark(0) is called but mark(1) is skipped; mark(2) is called and mark(3) is skipped; calls is `[0, 2]`; comparisons are `True False`.
16. Use bitwise operators for integer masks and boolean operators for control-flow conditions.
17. Operator overloads should return NotImplemented for unsupported operand types rather than inventing coercion.
18. Refactor complex conditions into named boolean variables or guard clauses and test equivalence.