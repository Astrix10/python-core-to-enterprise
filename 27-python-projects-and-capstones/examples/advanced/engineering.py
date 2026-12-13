"""A small, testable domain service with injected storage."""
from collections.abc import MutableMapping

class DuplicateTaskError(ValueError):
    pass

class TaskService:
    def __init__(self, storage: MutableMapping[int, str]) -> None:
        self._storage = storage

    def add(self, task_id: int, title: str) -> None:
        if task_id in self._storage:
            raise DuplicateTaskError(task_id)
        normalized = title.strip()
        if not normalized:
            raise ValueError("title cannot be empty")
        self._storage[task_id] = normalized

if __name__ == "__main__":
    service = TaskService({})
    service.add(1, "  Learn Python  ")
    print(service._storage)
