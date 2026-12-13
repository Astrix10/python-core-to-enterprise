"""Compile and execute every chapter example in an isolated temporary directory."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARGUMENTS = {\n    "01-introduction-to-python/examples/intermediate/arguments.py": ["Ada"],\n}\n\nEXAMPLE_FILES = sorted(
    path
    for chapter in ROOT.glob("[0-9][0-9]-*")
    for path in (chapter / "examples").rglob("*.py")
)

def main() -> int:
    failures: list[str] = []
    if not EXAMPLE_FILES:
        print("No chapter examples found.", file=sys.stderr)
        return 1

    for example in EXAMPLE_FILES:
        relative = example.relative_to(ROOT)
        try:
            source = example.read_text(encoding="utf-8")
            compile(source, str(relative), "exec")
            with tempfile.TemporaryDirectory(prefix="python-curriculum-") as workdir:
                completed = subprocess.run(
                    [sys.executable, str(example), *ARGUMENTS.get(relative.as_posix(), [])],
                    cwd=workdir,
                    text=True,
                    capture_output=True,
                    timeout=20,
                    check=False,
                    env={**os.environ, "PYTHONIOENCODING": "utf-8"},
                )
            if completed.returncode:
                failures.append(
                    f"{relative}: exit={completed.returncode}\n"
                    f"stdout:\n{completed.stdout}\nstderr:\n{completed.stderr}"
                )
            else:
                print(f"PASS {relative}")
        except (OSError, SyntaxError, subprocess.TimeoutExpired) as exc:
            failures.append(f"{relative}: {exc}")

    print(f"Validated {len(EXAMPLE_FILES)} Python examples.")
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
