# Internal Working — Variables, Types and Object References

A Python name is a binding to an object. Assignment creates or changes a binding; it does not copy the object. Multiple names can alias one mutable object. Rebinding a parameter does not rebind the caller's name, but mutating a shared mutable argument can be observed through other aliases.

A shallow copy creates a new outer container but retains references to its elements. `copy.deepcopy` recursively copies supported objects and uses memoization for recursive object graphs. Neither is universally appropriate for resources such as file handles or locks.

The language defines identity, equality, mutability and built-in type behavior. CPython details such as reference counting, allocator layout, small-integer caching and string interning are not correctness guarantees. `id()` is unique and constant during an object's lifetime, but its numeric value is implementation-defined.

`bool` is a subtype of `int`; therefore `isinstance(True, int)` is true. Binary floating point cannot exactly represent every decimal fraction. Use `decimal.Decimal` when decimal arithmetic requirements call for decimal semantics.

References: [Data model](https://docs.python.org/3/reference/datamodel.html), [copy module](https://docs.python.org/3/library/copy.html), [numeric types](https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex).