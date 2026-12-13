"""Intermediate: binary search with a half-open interval."""
def binary_search(values: list[int], target: int) -> int:
    low, high = 0, len(values)
    while low < high:
        middle = (low + high) // 2
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle
    return low if low < len(values) and values[low] == target else -1

if __name__ == "__main__":
    print(binary_search([1, 3, 5, 7], 5))
