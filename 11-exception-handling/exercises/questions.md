# Exception Handling — Exercises

1. Parse a port value and distinguish conversion from range errors.
2. Define custom exceptions for a configuration loader.
3. Chain a low-level ValueError into a domain exception.
4. Guarantee cleanup after a failed operation.
5. Handle a group of independent task failures with except* (Python 3.11+).
6. Write tests proving expected exceptions propagate and unexpected ones are not swallowed.

Constraints: narrow try blocks, no silent except, preserve causes.