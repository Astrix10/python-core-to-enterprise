import re

pattern = re.compile(r"[A-Z]{2}-[0-9]{4}")
for candidate in ["AB-1234", "ab-1234", "ABC-1234"]:
    print(candidate, bool(pattern.fullmatch(candidate)))