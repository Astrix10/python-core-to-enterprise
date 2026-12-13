# Project Lab — Typed In-Memory Repository

Build a generic repository abstraction that stores domain entities by identifier.

Requirements: define a Protocol for the identifier contract; use TypeVar/Generic where useful; distinguish missing values from None; type iterable/callable boundaries; avoid Any; include TypedDict for an external record shape; add runtime validation at deserialization boundary; document supported Python version.

Milestones: define contracts → generic implementation → static analysis → runtime validation → tests.

Acceptance: static checker passes, runtime tests cover invalid input, public APIs are typed and annotations remain understandable.