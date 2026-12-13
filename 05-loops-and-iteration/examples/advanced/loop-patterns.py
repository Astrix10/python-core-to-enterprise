values = [4, 8, 12, 16]
target = 12
for index, value in enumerate(values):
    if value == target:
        print("found at", index)
        break
else:
    print("not found")

# Avoid changing the list being traversed.
values = [1, 2, 3, 4]
remaining = [value for value in values if value % 2 == 0]
print(remaining)