"""Beginner: manage file lifetime with with."""
from pathlib import Path

path = Path("context-example.txt")
with path.open("w", encoding="utf-8") as handle:
    handle.write("resource lifetime\n")
with path.open(encoding="utf-8") as handle:
    print(handle.read(), end="")
