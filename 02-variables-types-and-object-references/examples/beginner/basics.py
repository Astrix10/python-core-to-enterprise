# Names bind to objects; assignment does not copy.
first = [1, 2]
second = first
second.append(3)
print(first, second, first is second)

# Equality compares values; identity compares objects.
a = [4, 5]
b = [4, 5]
print(a == b, a is b)
print(isinstance(True, int))