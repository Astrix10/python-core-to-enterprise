"""Beginner: stack and queue operations."""
from collections import deque

stack = []
stack.append("first")
stack.append("second")
print(stack.pop())

queue = deque(["first", "second"])
print(queue.popleft())
