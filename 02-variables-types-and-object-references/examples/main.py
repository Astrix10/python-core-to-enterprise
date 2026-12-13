"""Runnable example for Chapter 2: Variables Types and Object References."""

values = [1, 2]
alias = values
copy = values.copy()
alias.append(3)
print(values)  # [1, 2, 3]
print(copy)   # [1, 2]
print(values is alias, values == copy)
