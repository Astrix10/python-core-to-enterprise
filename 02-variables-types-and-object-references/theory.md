# Chapter 02 — Variables, Types and Object References

## 1. Names, objects and assignment
Python variables are names bound to objects. Assignment evaluates the right-hand side and binds the target name; it does not copy the object. Multiple names may refer to the same object (aliasing). Rebinding a name and mutating an object are different operations.

## 2. Dynamic and strong typing
The type belongs to the object, not permanently to a variable name. A name can be rebound to objects of different types. Python is strongly typed: unsupported operations generally raise TypeError rather than silently coercing arbitrary values.

## 3. Built-in types
Core scalar types include int, float, complex, bool and NoneType. str is immutable Unicode text. list, tuple, set and dict are collection types. bool is a subtype of int. Use isinstance when subclass relationships should count.

## 4. Mutability, identity and equality
Immutable objects cannot be changed in place. Lists, dictionaries and sets are mutable. A tuple is immutable as a container but may contain mutable objects. == compares values; is compares identity. Use is for singleton checks such as None.

## 5. Copying
Assignment creates an alias. A shallow copy creates a new outer container but shares nested objects. copy.deepcopy recursively copies supported object graphs; custom resources may need a domain-specific strategy.

## 6. Conversion and numeric precision
int(), float() and str() convert supported values; invalid text may raise ValueError and unsupported conversions TypeError. Binary floating point cannot exactly represent all decimal fractions. Use Decimal when decimal arithmetic semantics are required.

## Runnable example
```python
from copy import copy
source = [[1], [2]]
alias = source
shallow = copy(source)
source[0].append(9)
print(alias)
print(shallow)
```

Output:
```text
[[1, 9], [2]]
[[1, 9], [2]]
```

## Common mistakes
- Assuming assignment copies mutable objects.
- Using is for ordinary value comparison.
- Assuming tuple contents must be immutable.
- Relying on CPython integer caching or string interning.
- Comparing approximate float calculations with exact equality.

Further reading: [Data model](https://docs.python.org/3/reference/datamodel.html), [copy](https://docs.python.org/3/library/copy.html), [numeric types](https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex).