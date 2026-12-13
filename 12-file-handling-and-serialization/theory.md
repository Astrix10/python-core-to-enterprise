# File Handling and Serialization — Advanced Theory

## File objects and paths
open returns a file object. Use with to guarantee closure. pathlib.Path provides path operations without manual separator concatenation. Choose text or binary mode deliberately; text mode performs encoding/decoding and newline handling.

## Encoding and buffering
Specify encoding explicitly for portable text. UTF-8 is a common interchange choice. Buffered I/O reduces system calls; flush/close controls when buffered data is passed onward, but close does not universally guarantee physical durability.

## Structured formats
JSON is interoperable but supports a limited set of types. CSV requires deliberate delimiter, quoting and newline handling. Pickle is Python-specific and unsafe for untrusted input because loading can execute arbitrary code.

## Atomicity and durability
For safer replacement, write a temporary file in the target directory, close it, then replace the destination with os.replace. Atomicity and durability vary by filesystem/platform; production systems may also need fsync and recovery policies.

## Validation
Parsing validates syntax/format, not domain invariants. Validate untrusted content after parsing and handle UnicodeDecodeError, format errors and I/O failures at the right boundary.