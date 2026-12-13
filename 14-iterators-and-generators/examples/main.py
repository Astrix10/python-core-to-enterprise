"""Runnable example: Iterators and Generators."""

def chunks(text, size):
    for i in range(0, len(text), size): yield text[i:i+size]
print(list(chunks('abcdefgh',3)))
