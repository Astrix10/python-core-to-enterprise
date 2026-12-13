"""Intermediate: translate an exception while preserving its cause."""
class InputError(ValueError):
    pass

def parse_count(raw: str) -> int:
    try:
        return int(raw)
    except ValueError as exc:
        raise InputError("count must be an integer") from exc

if __name__ == "__main__":
    print(parse_count("12"))
