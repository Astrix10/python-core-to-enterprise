# Exception Handling — Worked Solution Guide

Use a dedicated conversion boundary:
```python
class ConfigurationError(ValueError):
    pass

def parse_port(raw: str) -> int:
    try:
        value = int(raw)
    except ValueError as exc:
        raise ConfigurationError("port must be an integer") from exc
    if not 1 <= value <= 65535:
        raise ConfigurationError("port is outside the valid range")
    return value
```
Conversion and domain validation are separate failure modes. Catch only where recovery or translation is possible. Use with/finally for cleanup and test both success and failure paths.