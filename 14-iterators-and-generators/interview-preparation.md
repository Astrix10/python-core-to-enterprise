# Iterators and Generators — Interview Preparation

**Core explanation:** An iterable can provide an iterator; an iterator yields values through next() and signals completion with StopIteration. Generators implement this protocol using yield and suspended execution, enabling lazy pipelines.

**Follow-ups:** Iterable vs iterator; yield vs return; generator exhaustion; yield from; send/throw/close; resource cleanup; eager vs lazy trade-offs.

**Coding prompts:** implement a custom iterator; stream a large file; build a batching generator; handle early consumer termination safely.

**Evaluation:** protocol correctness, laziness, resource management, edge cases and memory analysis.