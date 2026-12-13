"""Intermediate: import-safe entry point."""
def normalize(value: str) -> str:
    return " ".join(value.split()).casefold()

def main() -> None:
    print(normalize("  Python   Packages "))

if __name__ == "__main__":
    main()
