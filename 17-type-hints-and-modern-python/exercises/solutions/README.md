# Type Hints — Worked Solution Guide

Define a Protocol for the smallest required behavior and parameterize functions with a TypeVar bounded by that Protocol. This enables structural typing without requiring concrete inheritance.

Use TypedDict for dictionary-shaped interchange data and validate it at deserialization boundaries. Use dataclasses for domain records with behavior/invariants. Use ParamSpec to preserve callable parameters in decorators. Static analysis and runtime validation solve different problems; keep both where required.