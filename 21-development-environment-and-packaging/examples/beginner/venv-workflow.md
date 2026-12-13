# Beginner — Isolated Environment

From the project root:

```bash
python -m venv .venv
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
# macOS/Linux
source .venv/bin/activate
python -m pip install --upgrade pip
python --version
```

Deactivate with `deactivate`. Do not commit the .venv directory.