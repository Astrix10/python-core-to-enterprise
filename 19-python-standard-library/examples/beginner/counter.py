"""Beginner: count values with Counter."""
from collections import Counter

words = ["red", "blue", "red", "green", "red"]
print(Counter(words).most_common(2))
