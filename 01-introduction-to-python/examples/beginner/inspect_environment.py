"""Inspect basic information about the running Python interpreter."""

import platform
import sys


def main() -> None:
    print(f"Python version: {sys.version}")
    print(f"Implementation: {platform.python_implementation()}")
    print(f"Executable: {sys.executable}")
    print(f"Platform: {platform.platform()}")


if __name__ == "__main__":
    main()
