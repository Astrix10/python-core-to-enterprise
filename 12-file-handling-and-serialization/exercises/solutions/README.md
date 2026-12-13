# File Handling — Worked Solution Guide

Use Path.open with encoding="utf-8" for text and mode="rb" for bytes. Open CSV with newline="". Parse first, then validate domain invariants. For replacement, write to a temporary file in the destination directory, close it, then call os.replace; clean up leftovers in finally.

Test malformed input and I/O failures with tempfile.TemporaryDirectory. Do not assume os.replace alone guarantees power-loss durability; filesystem and platform behavior matter.