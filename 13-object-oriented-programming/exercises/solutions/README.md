# Object-Oriented Programming — Worked Solution Guide

Represent immutable values with frozen dataclasses and validate in __post_init__. Keep nested mutable members out of value objects unless their ownership is explicit. Inject collaborators through constructors and prefer composition when a class uses another capability rather than being a true subtype.

For multiple inheritance, design cooperative methods that call super() consistently and test the complete MRO. Use descriptors only when the behavior is reusable and clearer than a property.