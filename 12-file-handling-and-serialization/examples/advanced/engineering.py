"""Write JSON using a temporary file and replace."""
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

def write_json(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_name: str | None = None
    try:
        with NamedTemporaryFile("w", encoding="utf-8", dir=path.parent,
                                delete=False) as handle:
            temporary_name = handle.name
            json.dump(payload, handle, ensure_ascii=False, indent=2)
            handle.write("\\n")
        os.replace(temporary_name, path)
    finally:
        if temporary_name and os.path.exists(temporary_name):
            os.unlink(temporary_name)

if __name__ == "__main__":
    write_json(Path("sample.json"), {"language": "Python", "version": 3})
