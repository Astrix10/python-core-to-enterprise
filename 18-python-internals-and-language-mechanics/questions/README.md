# Python Internals — Complete Question Bank

## Beginner
1. What are identity, type and value?
2. What is a namespace?
3. What are special methods?
4. What is MRO?
5. What is garbage collection?

## Intermediate
1. Explain descriptor lookup.
2. Compare __getattribute__ and __getattr__.
3. Explain C3 MRO and super().
4. What does sys.getsizeof measure?
5. What does dis reveal?

## Advanced
1. Distinguish CPython reference counting from language guarantees.
2. Explain cyclic GC limitations.
3. Explain why __del__ is unsafe for resource management.
4. Design a descriptor with data validation.
5. Interpret bytecode without relying on opcode stability.

## Output prediction
A disassembly can change between Python releases while the function's observable result remains the same.

## Scenario
A library depends on object id reuse and a specific opcode. Refactor it to use documented contracts.

See [worked answers](answers-and-explanations.md).