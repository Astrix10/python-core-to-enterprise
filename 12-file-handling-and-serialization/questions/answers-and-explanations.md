# File Handling and Serialization — Questions and Worked Answers

## Beginner
1. **with:** enters a context manager and ensures its exit protocol runs, normally closing a file.
2. **Text vs binary:** text mode decodes/encodes str; binary mode reads/writes bytes.
3. **pathlib:** provides path objects and methods rather than manual separator concatenation.

## Intermediate
4. **Encoding:** specify it at text boundaries so behavior does not depend on platform defaults.
5. **JSON vs pickle:** JSON is interoperable and constrained; pickle is Python-specific and unsafe for untrusted data.
6. **CSV newline:** use newline="" when opening CSV files so the csv module handles newline conventions.
7. **Atomic replacement:** write a temporary file then replace the target; exact guarantees depend on filesystem and platform.

## Advanced
8. **Validation:** parsing validates syntax/format, not business invariants.
9. **Buffering:** flush passes buffered data onward but is not a universal durability guarantee.
10. **Failure cleanup:** use finally or context managers to remove temporary artifacts after failures.

## Worked solution
Write to a temporary file in the destination directory and call os.replace after successful serialization. A finally block removes leftover temporary files. For crash durability, consider fsync and filesystem-specific guarantees.

## Exercises
Implement JSON load/dump with validation; parse CSV with quoted delimiters; test missing files and invalid UTF-8; reject untrusted pickle; test replacement failure paths.