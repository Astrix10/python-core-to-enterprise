# Decorators and Closures — Worked Solution Guide

A closure counter stores state in an enclosing local and updates it with nonlocal. Late binding can be fixed by a factory that creates a fresh cell per iteration or by binding the current value in a default argument.

A robust decorator uses functools.wraps, forwards *args/**kwargs and returns or raises exactly as the wrapped function does unless the decorator contract says otherwise. Retry decorators must cap attempts, catch only declared transient exceptions and avoid retrying non-idempotent operations blindly.