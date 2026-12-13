"""Runnable example for Chapter 6: Strings and Text Processing."""

text = "  Python Core  "
clean = text.strip().casefold()
print(clean[0:6])
print(f"Length: {len(clean)}")
raw = "café".encode("utf-8")
print(raw.decode("utf-8"))
