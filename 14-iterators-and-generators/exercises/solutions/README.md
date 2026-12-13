# Iterators and Generators — Worked Solution Guide

A custom iterator stores its current position, returns itself from __iter__, and advances in __next__. Raise StopIteration after the final item. For generators, use yield and keep only the minimal state needed for the next item.

A batching generator should validate size before consuming input, yield full batches, then yield a final partial batch. If a generator owns a resource, place acquisition/release inside a context manager or try/finally and test early termination.