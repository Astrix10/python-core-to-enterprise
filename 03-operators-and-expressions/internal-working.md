# Internal Working — Operators and Expressions

The language reference defines operator precedence, associativity and evaluation order. Parentheses clarify intent. `and` and `or` short-circuit and return one of their operands; `not` returns a bool. For `x and y`, y is evaluated only when x is truthy; for `x or y`, y is evaluated only when x is falsy.

Comparison chaining (`a < b < c`) evaluates the middle expression only once. Rich comparisons may invoke special methods such as `__lt__` and `__eq__`. Bitwise operators operate on integers and are not substitutes for boolean operators.

Floor division rounds toward negative infinity: `-7 // 2 == -4`. Modulo follows the corresponding floor-division identity. User-defined classes can customize operators through special methods, but overloads should preserve intuitive semantics.

References: [Expressions](https://docs.python.org/3/reference/expressions.html), [operator module](https://docs.python.org/3/library/operator.html).