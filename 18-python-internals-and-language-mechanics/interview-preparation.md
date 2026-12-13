# Python Internals — Interview Preparation

**Core explanation:** Python defines an object model and protocols; implementations realize them differently. CPython uses reference counting and cyclic GC, but these are not universal guarantees. Attribute lookup uses descriptors and MRO; bytecode is implementation/version-specific.

**Follow-ups:** identity/type/value; descriptor precedence; C3 MRO; super(); reference counting vs cyclic GC; finalization; bytecode; shallow size vs total memory.

**Coding prompts:** implement a descriptor; inspect a class MRO; use tracemalloc to compare allocations.

**Evaluation:** conceptual accuracy, portability awareness, correct use of inspection tools and avoidance of unsupported assumptions.