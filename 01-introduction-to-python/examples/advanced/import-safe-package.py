"""Advanced: separate reusable API from program entry point."""
def normalize_name(value: str) -> str:
    normalized = " ".join(value.split())
    if not normalized:
        raise ValueError("name cannot be empty")
    return normalized.title()

def main() -> None:
    print(normalize_name("  ada lovelace "))

if __name__ == "__main__":
    main()
