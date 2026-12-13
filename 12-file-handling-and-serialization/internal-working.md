# File and Serialization Internals

Text file objects translate between bytes and str through an encoding/decoding layer and may normalize newlines. Binary mode exposes bytes without text decoding. Buffering can defer writes; flush transfers buffered data to the underlying stream but does not universally guarantee physical durability.

JSON reconstructs supported primitive/container values. Pickle is Python-specific and must never be loaded from untrusted sources. Filesystem replace behavior and durability vary by operating system and filesystem.

References: [I/O](https://docs.python.org/3.12/library/io.html), [pathlib](https://docs.python.org/3.12/library/pathlib.html), [json](https://docs.python.org/3.12/library/json.html), [csv](https://docs.python.org/3.12/library/csv.html), [pickle security warning](https://docs.python.org/3.12/library/pickle.html).