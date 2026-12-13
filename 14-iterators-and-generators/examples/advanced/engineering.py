"""Stream records while preserving bounded memory."""
from collections.abc import Iterable, Iterator

def batched_totals(values: Iterable[int], size: int) -> Iterator[int]:
    if size <= 0:
        raise ValueError("size must be positive")
    batch_total = 0
    count = 0
    for value in values:
        batch_total += value
        count += 1
        if count == size:
            yield batch_total
            batch_total = 0
            count = 0
    if count:
        yield batch_total

if __name__ == "__main__":
    print(list(batched_totals(range(1, 8), 3)))
