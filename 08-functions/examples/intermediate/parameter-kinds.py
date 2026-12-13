"""Intermediate: positional-only and keyword-only parameters."""
def describe(name: str, /, *, active: bool = True) -> str:
    status = "active" if active else "inactive"
    return f"{name}: {status}"

if __name__ == "__main__":
    print(describe("Ada", active=False))
