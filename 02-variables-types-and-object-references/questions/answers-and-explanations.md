# Answers and Explanations — Variables, Types and Object References

1. **Name binding:** a name refers to an object. Assignment changes a binding; it does not clone the object.
2. **Dynamic typing:** names can be rebound to objects of different types. **Strong typing:** unsupported mixed operations do not silently coerce arbitrary values.
3. Lists, dictionaries and sets are mutable. Integers, floats, booleans and strings are immutable. Tuple immutability is shallow.
4. `==` compares values according to equality semantics; `is` checks whether both references denote the same object.
5. `None` is a singleton, so `value is None` is the correct identity test.
6. True: bool is a subtype of int.
7. Assignment creates another binding. A shallow copy creates a new outer container; a deep copy recursively copies supported members.
8. Invalid integer text raises ValueError. Catch expected conversion failures at input boundaries.
9. A tuple containing a list is unhashable because its elements must all be hashable.
10. `isinstance` includes subclasses; `type(x) is T` checks exact type identity.
11. Decimal is useful when decimal arithmetic semantics are required, such as monetary values with explicit scale/rounding policy.
12. id is stable and unique for an object's lifetime; it is not a portable memory address contract.
13. Python passes object references by assignment. Rebinding a parameter is local; mutation of a shared mutable object is visible through aliases.
14. Default mutable arguments are created once at function definition; use None sentinel and allocate inside.
15. CPython caching/interning and object layout are implementation details, not correctness guarantees.

Output exercise: first line `[1, 2, 3] True`; second `[[1, 9], [2]]`; third `True False`; fourth `True`.