"""Beginner: run independent tasks in a thread pool."""
from concurrent.futures import ThreadPoolExecutor

def square(value: int) -> int:
    return value * value

if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=2) as executor:
        print(list(executor.map(square, range(5))))
