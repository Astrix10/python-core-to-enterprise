"""Runnable example for Chapter 5: Loops and Iteration."""

scores = [72, 88, 91]
for index, score in enumerate(scores, start=1):
    print(index, score)
for name, score in zip(["A", "B"], scores):
    print(name, score)
