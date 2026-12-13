# Exception Handling — Advanced Theory

## Errors and exceptions
Syntax errors prevent parsing; exceptions arise during execution. Exceptions form a class hierarchy rooted at BaseException. Application code should generally catch Exception or specific expected subclasses, not BaseException, which includes process-control exceptions such as KeyboardInterrupt and SystemExit.

## Handling structure
try encloses risky operations. except handles matching exceptions; else runs only when no exception occurs in the try suite; finally runs during normal and exceptional exit. Keep try blocks narrow so handlers do not hide unrelated bugs.

## Raising and chaining
Use raise to signal a violated contract. Use raise NewError(...) from exc to preserve causal context. Custom exceptions should communicate domain-specific failure without duplicating built-in meanings.

## Cleanup and groups
Use context managers for deterministic resource cleanup. finally is appropriate for cleanup that must run regardless of success. ExceptionGroup and except* (Python 3.11+) support handling multiple concurrent failures.

## Assertions
assert is for developer invariants, not user-input validation: optimized execution may remove assertions. Validate external input explicitly.

## Design
Catch exceptions where recovery is possible. Preserve traceback and context; log once at an appropriate boundary rather than swallowing or repeatedly logging and rethrowing.