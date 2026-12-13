# Standard Library — Worked Solution Guide

Use Counter for counts and most_common; defaultdict(list) for grouping; deque for two-ended queues; itertools for lazy composition. Use aware datetimes and ZoneInfo for civil-time conversion, but store/compare instants consistently (often UTC). Use monotonic for elapsed durations.

For subprocess, pass a sequence of arguments, capture output deliberately, set timeout and check return code. Avoid shell=True with untrusted values. Configure logging once at the application boundary.