# Decorator and Closure Internals

Function objects expose closure cells through __closure__ and code metadata through __code__. A decorator is ordinary function application at definition time; there is no separate runtime decorator mechanism. Multiple decorators are nested calls in a defined order.

functools.wraps copies useful metadata and sets __wrapped__ to support introspection. It does not automatically guarantee that a wrapper's runtime behavior or signature matches the wrapped callable.

References: [Function definitions](https://docs.python.org/3.12/reference/compound_stmts.html#function-definitions), [Data model](https://docs.python.org/3.12/reference/datamodel.html), [functools.wraps](https://docs.python.org/3.12/library/functools.html#functools.wraps).