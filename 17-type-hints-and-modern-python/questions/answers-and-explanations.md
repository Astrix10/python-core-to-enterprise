# Type Hints — Questions and Worked Answers

## Beginner
1. **Are annotations enforced?** No; ordinary annotations are metadata for tools and readers.
2. **Any vs object:** Any opts out of static checking; object requires safe narrowing before specialized use.
3. **Union:** T | U means a value may satisfy either type.

## Intermediate
4. **Protocol vs ABC:** Protocol supports structural typing; ABC uses nominal inheritance and can provide implementation.
5. **TypedDict:** describes expected keys and value types of a dictionary-shaped record.
6. **NewType:** distinguishes values to static tools without creating a new runtime class.
7. **Callable and Iterable:** prefer collections.abc contracts for function and iteration interfaces.

## Advanced
8. **Variance:** determines safe substitutability of generic types; mutable containers are typically invariant.
9. **ParamSpec:** preserves parameter signatures through higher-order wrappers.
10. **PEP 695:** Python 3.12 adds type parameter syntax and the type statement.

## Output-based
A function annotated -> int can still return a str at runtime unless explicit runtime validation is added.

## Worked solution
Define a Protocol with the required attribute or method, then type a generic function against that protocol. Concrete classes need not inherit from it to satisfy structural typing.

## Exercises
Type a repository interface; replace Any with precise unions; annotate a decorator with ParamSpec; configure a static checker and resolve errors.