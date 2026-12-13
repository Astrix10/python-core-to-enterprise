"""Runnable example: File Handling and Serialization."""

import json
from pathlib import Path
p=Path('settings.json')
p.write_text(json.dumps({'theme':'dark'}), encoding='utf-8')
print(json.loads(p.read_text(encoding='utf-8')))
p.unlink()
