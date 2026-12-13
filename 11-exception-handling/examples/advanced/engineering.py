"""Preserve causal context while translating an error."""
class ConfigurationError(Exception):
    """Raised when application configuration is invalid."""

def parse_port(raw: str) -> int:
    try:
        port = int(raw)
    except ValueError as exc:
        raise ConfigurationError(f"invalid port: {raw!r}") from exc
    if not 1 <= port <= 65535:
        raise ConfigurationError("port must be between 1 and 65535")
    return port

if __name__ == "__main__":
    print(parse_port("8080"))
