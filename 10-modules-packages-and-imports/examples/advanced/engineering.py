"""Import-safe module entry point example."""
def normalize_label(value: str) -> str:
    return " ".join(value.split()).casefold()

def main() -> None:
    print(normalize_label("  Python   Core "))

if __name__ == "__main__":
    main()
