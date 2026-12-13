# Chapter 03 — Operators and Expressions

## 1. Arithmetic
Python provides +, -, *, /, //, %, **. True division returns a quotient; floor division rounds down toward negative infinity. Modulo follows the floor-division identity, so negative operands require care.

## 2. Comparisons
==, !=, <, <=, > and >= compare values. Chained comparisons such as low <= value < high are supported and evaluate the middle expression once. Membership uses in; identity uses is.

## 3. Boolean operators and truthiness
and/or short-circuit and return one of their operands, not necessarily bool. not returns bool. Empty containers, zero, False and None are falsy. Use and/or for boolean logic, not bitwise &/|.

## 4. Bitwise operators
&, |, ^, ~, << and >> operate on integer bit patterns. They are useful for masks and flags. They are not replacements for boolean control flow.

## 5. Precedence and associativity
Operators have defined precedence and associativity. Parenthesize complex expressions to communicate intent. Avoid expressions whose correctness depends on readers remembering a long precedence chain.

## 6. Operator overloading
Classes can implement methods such as __add__, __eq__ and __lt__. Return NotImplemented for unsupported operand types so Python can try reflected operations or raise an appropriate error.

## Runnable example
```python
print(7 / 2, 7 // 2, -7 // 2, 7 % 2)
print("" or "fallback")
print(1 < 3 < 5)
```

Output:
```text
3.5 3 -4 1
fallback
True
```

## Common mistakes
- Assuming floor division truncates toward zero.
- Assuming and/or always return bool.
- Confusing identity with equality.
- Using bitwise operators for conditions.
- Writing dense expressions with implicit precedence.

Further reading: [Expressions](https://docs.python.org/3/reference/expressions.html), [operator module](https://docs.python.org/3/library/operator.html).