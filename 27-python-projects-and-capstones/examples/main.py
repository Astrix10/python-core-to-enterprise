"""Runnable example: Python Projects and Capstones."""

from pathlib import Path
files = sorted(p.name for p in Path('.').glob('*.py'))
print('Python files:', files)
