from collections import Counter

values = [4, 1, 4, 2, 1, 4]
print(Counter(values))
print(sorted(set(values)))
mapping = {value: value * value for value in values}
print(mapping)
# A tuple is hashable only if all its members are hashable.
print({("x", 1): "valid"})
