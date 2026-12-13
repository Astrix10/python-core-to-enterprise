for value in range(5):
    if value == 1:
        continue
    if value == 4:
        break
    print(value)
else:
    print("completed without break")
print("after loop")