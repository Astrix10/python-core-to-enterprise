# Object-Oriented Programming — Advanced Theory

## Classes and instances
A class defines a type and a namespace; calling it typically constructs an instance through __new__ and initializes it through __init__. Instance attributes belong to the instance; class attributes are shared through class lookup unless shadowed.

## Encapsulation and invariants
Python uses conventions and name mangling rather than strict private access modifiers. Expose behavior through methods and properties; validate state transitions at boundaries. A property is useful when attribute access should preserve a stable API while enforcing an invariant.

## Inheritance and composition
Inheritance models substitutability and shared behavior. Prefer composition when a type merely uses another object's capability. Multiple inheritance follows method resolution order (MRO); cooperative methods should use super() consistently.

## Polymorphism and protocols
Duck typing relies on supported behavior rather than exact concrete type. Abstract base classes can define nominal contracts; protocols support structural typing. Avoid deep inheritance trees and fragile base-class coupling.

## Dataclasses and special methods
dataclasses reduce boilerplate for data-centric types. Choose frozen/order/slots options deliberately. Special methods integrate objects with Python protocols; implement only coherent semantics.

## Design
Favor high cohesion, explicit dependencies, small public APIs and tests of invariants.