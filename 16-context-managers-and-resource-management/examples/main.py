"""Runnable example: Context Managers and Resource Management."""

from contextlib import contextmanager
@contextmanager
def managed(value):
 print('acquire')
 try: yield value
 finally: print('release')
with managed(42) as value: print(value)
