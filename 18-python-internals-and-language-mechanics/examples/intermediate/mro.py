"""Intermediate: inspect method resolution order."""
class Root: pass
class Left(Root): pass
class Right(Root): pass
class Combined(Left, Right): pass

if __name__ == "__main__":
    print([cls.__name__ for cls in Combined.__mro__])
