"""Beginner: isolate a small domain rule."""
def normalize_title(value: str) -> str:
    title = " ".join(value.split())
    if not title:
        raise ValueError("title cannot be empty")
    return title

if __name__ == "__main__":
    print(normalize_title("  Python   Project "))
