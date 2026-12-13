text = "café"
encoded = text.encode("utf-8")
print(encoded)
print(encoded.decode("utf-8"))
try:
    encoded.decode("ascii")
except UnicodeDecodeError as exc:
    print(type(exc).__name__)