"""Inspect bytecode and shallow object size without depending on either."""
import dis
import sys

def calculate(value: int) -> int:
    return value * 2 + 1

if __name__ == "__main__":
    dis.dis(calculate)
    sample = [1, 2, 3]
    print("shallow bytes:", sys.getsizeof(sample))
