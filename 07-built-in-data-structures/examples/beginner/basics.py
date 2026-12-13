items = ["pear", "apple", "pear"]
items.append("banana")
print(items)
print(tuple(items))
print(set(items))
print({"count": len(items), "unique": len(set(items))})