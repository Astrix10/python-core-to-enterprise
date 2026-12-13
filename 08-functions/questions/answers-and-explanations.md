# Functions — Question Bank and Worked Answers

## Beginner
1. **print vs return:** print writes to a stream; return sends a value to the caller and ends the function.
2. **Default arguments:** defaults are evaluated once at definition time. A mutable default is shared across calls; use None and allocate inside.
3. **Parameter binding:** positional arguments bind by position; keyword arguments bind by parameter name.

## Intermediate
4. **Parameter kinds:** / marks positional-only parameters; * marks keyword-only parameters; *args and **kwargs collect additional arguments.
5. **LEGB:** lookup proceeds through local, enclosing, global and built-in namespaces.
6. **Closure:** a nested function retains access to variables in an enclosing scope after that scope returns.
7. **Late binding:** closures created in a loop can all observe the final loop value because they share a cell.

## Advanced
8. **Recursion:** state a base case and progress measure; Python does not promise tail-call optimization.
9. **Annotations:** annotations support documentation and tooling but do not enforce runtime types by themselves.
10. **Decorators:** a decorator receives a callable and returns a replacement callable; preserve metadata with functools.wraps.

## Output-based
```python
def append(value, items=[]):
    items.append(value)
    return items
print(append(1))
print(append(2))
```
Output: [1], then [1, 2]. The same default list is reused.

## Worked solution
```python
def append_safely(value: int, items: list[int] | None = None) -> list[int]:
    result = [] if items is None else items.copy()
    result.append(value)
    return result
```
This returns a new outer list and does not mutate the caller's list. Nested objects remain shared; document or deepen the copy if required.

## Exercises
Implement a keyword-only rounding policy; build a closure counter; inspect a callable signature; replace recursive traversal with an explicit stack; test invalid and boundary inputs.