# Testing and Debugging Internals

unittest discovers TestCase methods according to naming conventions and runs setup/teardown hooks around tests. unittest.mock replaces dependencies at lookup sites; patch where the object is used, not necessarily where it was originally defined.

Coverage tools observe executed lines/branches, not semantic correctness. A passing suite is evidence only for the cases and assertions it contains. Python's debugger uses tracing hooks; heavy tracing can alter timing and performance.

References: [unittest](https://docs.python.org/3.12/library/unittest.html), [unittest.mock](https://docs.python.org/3.12/library/unittest.mock.html), [pdb](https://docs.python.org/3.12/library/pdb.html), [doctest](https://docs.python.org/3.12/library/doctest.html).