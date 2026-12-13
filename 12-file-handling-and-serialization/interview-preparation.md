# File Handling and Serialization — Interview Preparation

**Core explanation:** Use context managers for resource lifetime, pathlib for paths and explicit encodings at text boundaries. JSON and CSV are interoperable formats with their own constraints. Pickle must not be used with untrusted data. Separate parsing from domain validation.

**Follow-ups:** Text vs binary; buffering; newline=""; atomic replacement; flush vs fsync; JSON limitations; pickle risks; encoding errors.

**Coding prompts:** implement validated CSV import; write JSON through a temporary file; test cleanup and invalid encoding with temporary directories.

**Evaluation:** resource safety, portability, validation, failure handling, serialization safety and tests.