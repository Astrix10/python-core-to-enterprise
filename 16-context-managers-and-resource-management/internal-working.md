# Context Manager Internals

The with statement evaluates the context expression, obtains its context manager methods, enters the manager, executes the suite and invokes exit handling on completion or exception. __exit__ may suppress an exception only by returning true. Generator-based context managers translate the code around yield into enter/exit behavior.

async with awaits asynchronous entry and exit methods. ExitStack maintains a stack of cleanup callbacks and unwinds them in reverse registration order.

References: [with statement](https://docs.python.org/3.12/reference/compound_stmts.html#the-with-statement), [contextlib](https://docs.python.org/3.12/library/contextlib.html).