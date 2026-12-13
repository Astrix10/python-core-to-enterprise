# Context Managers and Resource Management — Advanced Theory

## Resource lifetime
Files, locks, temporary directories and transactions have lifetimes that should be explicit. A context manager defines entry and exit behavior and is used through with.

## Protocol
A synchronous context manager implements __enter__ and __exit__. __exit__ receives exception information and may suppress an exception by returning a truthy value. Suppression should be rare and explicit. The with statement guarantees exit handling when control leaves the suite, including exceptional exit.

## contextlib
contextlib.contextmanager turns a generator function into a context manager: code before yield is entry; code after yield is exit/cleanup. Use try/finally around yield for reliable cleanup. ExitStack supports a dynamic number of resources.

## Async context managers
Async context managers use __aenter__ and __aexit__ with async with. They are useful when acquisition/release requires awaiting.

## Engineering principles
Acquire resources as late as practical, release them deterministically, avoid suppressing unknown exceptions, and test cleanup on both success and failure paths.