"""Intermediate: inject storage rather than creating it globally."""
from collections.abc import MutableMapping

class TaskService:
    def __init__(self, storage: MutableMapping[int, str]) -> None:
        self._storage = storage

    def add(self, task_id: int, title: str) -> None:
        if task_id in self._storage:
            raise ValueError("duplicate task id")
        self._storage[task_id] = title.strip()

if __name__ == "__main__":
    store: dict[int, str] = {}
    TaskService(store).add(1, "Learn Python")
    print(store)
