"""Runnable example: Object-Oriented Programming."""

from dataclasses import dataclass
@dataclass
class User:
    username: str
    active: bool = True
u=User('ada')
u.active=False
print(u)
