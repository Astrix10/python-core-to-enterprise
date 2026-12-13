names = ["Ada", "Grace", "Linus"]
scores = [91, 95, 88]
for index, name in enumerate(names, start=1):
    print(index, name)
for name, score in zip(names, scores, strict=True):
    print(f"{name}: {score}")