"""Advanced investigation for Variables, Types and Object References."""

left=[1,2]; right=left; right.append(3); print(left, left is right)
x=[4,5]; y=[4,5]; print(x==y, x is y)
print(int('42'), isinstance(True,int))

# Advanced task: add validation, tests and a documented edge case.
