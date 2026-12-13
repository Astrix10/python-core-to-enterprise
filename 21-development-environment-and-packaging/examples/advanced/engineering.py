"""Inspect the active environment and installed distribution metadata."""
import sys
from importlib.metadata import distributions

print("interpreter:", sys.executable)
print("version:", sys.version.split()[0])
for distribution in sorted(distributions(), key=lambda item: (item.metadata["Name"] or "").lower()):
    name = distribution.metadata["Name"]
    if name:
        print(name, distribution.version)
