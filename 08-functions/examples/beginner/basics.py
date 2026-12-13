"""Beginner: define, call, and return from functions."""
def greet(name: str) -> str:
    return f"Hello, {name}!"

def main() -> None:
    message = greet("Ada")
    print(message)

if __name__ == "__main__":
    main()
