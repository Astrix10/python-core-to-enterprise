"""Beginner: preserve first-seen order while removing duplicates."""
values = [3, 1, 3, 2, 1]
result = list(dict.fromkeys(values))
print(result)
