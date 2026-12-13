"""Intermediate: serialize structured data as JSON."""
import json

record = {"name": "Ada", "active": True, "scores": [9, 10]}
encoded = json.dumps(record, ensure_ascii=False, sort_keys=True)
decoded = json.loads(encoded)
print(decoded["name"], sum(decoded["scores"]))
