"""Beginner: define a class and create an instance."""
class User:
    def __init__(self, name: str) -> None:
        self.name = name

    def greet(self) -> str:
        return f"Hello, {self.name}"

if __name__ == "__main__":
    print(User("Ada").greet())
