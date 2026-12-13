"""Runnable example: Data Structures and Algorithms with Python."""

def binary_search(a, target):
    left, right = 0, len(a)-1
    while left <= right:
        mid = (left+right)//2
        if a[mid] == target: return mid
        if a[mid] < target: left = mid+1
        else: right = mid-1
    return -1
print(binary_search([1,3,5,7],5))
