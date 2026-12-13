"""Intermediate: immutable value object with validation."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: float
    y: float

    def distance_squared(self, other: "Point") -> float:
        return (self.x - other.x) ** 2 + (self.y - other.y) ** 2

if __name__ == "__main__":
    print(Point(0, 0).distance_squared(Point(3, 4)))
