"""Beginner: read and write UTF-8 text."""
from pathlib import Path

path = Path("example.txt")
path.write_text("Hello, Python!\n", encoding="utf-8")
print(path.read_text(encoding="utf-8"), end="")
