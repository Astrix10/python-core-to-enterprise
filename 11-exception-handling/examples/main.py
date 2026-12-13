"""Runnable example for Exception Handling."""

def parse_age(raw: str) -> int:
    try:
        age = int(raw)
    except ValueError as exc:
        raise ValueError('age must be an integer') from exc
    if age < 0:
        raise ValueError('age cannot be negative')
    return age
print(parse_age('21'))
