command = ("move", 3, 4)
match command:
    case ("move", x, y) if x >= 0 and y >= 0:
        print("move", x, y)
    case ("move", _, _):
        print("invalid coordinates")
    case _:
        print("unknown command")