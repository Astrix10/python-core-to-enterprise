"""Intermediate: lower-bound binary search."""
def lower_bound(values: list[int], target: int) -> int:
    low, high = 0, len(values)
    while low < high:
        middle = (low + high) // 2
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle
    return low

if __name__ == "__main__":
    print(lower_bound([1, 2, 2, 4], 2))
