"""Intermediate: define a structural contract."""
from typing import Protocol

class Named(Protocol):
    name: str

def label(value: Named) -> str:
    return value.name.upper()

class Product:
    def __init__(self, name: str) -> None:
        self.name = name

if __name__ == "__main__":
    print(label(Product("python")))
