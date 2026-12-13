# Object-Oriented Programming — Questions and Worked Answers

## Beginner
1. **Class vs instance:** a class defines a type; an instance is an object created from it.
2. **Class vs instance attribute:** class attributes are found through class lookup; instance attributes usually store per-instance state.
3. **self:** conventional name for the instance passed to an instance method.

## Intermediate
4. **Composition vs inheritance:** composition delegates to collaborators; inheritance specializes/substitutes a base type.
5. **MRO:** method resolution order determines lookup order in multiple inheritance; inspect __mro__.
6. **super():** follows cooperative MRO rather than hard-coding a direct parent.
7. **Property:** controls attribute access while preserving an attribute-like API.

## Advanced
8. **Descriptor:** an object defining __get__, __set__ or __delete__ participates in attribute access.
9. **Dataclass frozen:** prevents ordinary field reassignment but does not recursively freeze nested objects.
10. **Protocol:** a structural contract based on supported operations rather than inheritance.

## Output-based
A class attribute is visible through an instance until an instance attribute of the same name shadows it.

## Worked design
Model immutable value objects as frozen dataclasses; validate invariants in __post_init__. Use composition for collaborators such as repositories or clocks. Test public behavior rather than internal dictionaries.

## Exercises
Implement a validated value object; compare composition and inheritance; build a cooperative multiple-inheritance example; test equality/hash semantics.