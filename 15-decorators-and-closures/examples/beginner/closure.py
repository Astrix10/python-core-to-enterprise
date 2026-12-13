"""Beginner: closure retains enclosing state."""
def make_counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

if __name__ == "__main__":
    counter = make_counter()
    print(counter(), counter())
