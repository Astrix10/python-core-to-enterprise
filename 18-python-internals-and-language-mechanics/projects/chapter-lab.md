# Project Lab — Python Runtime Observatory

Build a diagnostic toolkit that inspects callables, class MRO, descriptors, bytecode and memory allocations.

Requirements: use inspect, dis, gc, sys and tracemalloc; label implementation-specific observations; report shallow vs traced memory distinctly; never use internal values for application correctness; include tests for portable behavior.

Milestones: callable inspector → MRO/descriptor explorer → bytecode report → allocation experiment → portability report.

Acceptance: reproducible experiments, version metadata, clear caveats and separation of language semantics from CPython observations.