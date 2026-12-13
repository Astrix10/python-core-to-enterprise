# Function Internals

A function call creates an execution frame with local bindings and references to its code object and global namespace. CPython represents functions, frames and code objects with implementation-specific structures; portable applications should depend on call semantics, not object layout.

Closures retain cell references for free variables rather than automatically snapshotting values. Default arguments are evaluated at function-definition time. Generator functions return generator iterators when called; their bodies begin executing as iteration advances.

Inspect __code__, __defaults__, __closure__ and inspect.signature when useful, but avoid relying on CPython bytecode or internal frame layouts for application correctness.

References: [Execution model](https://docs.python.org/3.12/reference/executionmodel.html), [Function definitions](https://docs.python.org/3.12/reference/compound_stmts.html#function-definitions), [inspect](https://docs.python.org/3.12/library/inspect.html).