"""Runnable example: Python Internals and Language Mechanics."""

import dis
def combine(a,b): return a+b
dis.dis(combine)
print(combine.__code__.co_varnames)
