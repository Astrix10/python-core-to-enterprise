# Interview Preparation

**Interview-ready:** Python str is immutable Unicode text; bytes is a sequence of byte values. encode converts text to bytes and decode converts bytes to text. len counts code points, not user-perceived grapheme clusters. Use explicit encodings at I/O boundaries and re.fullmatch for whole-input validation.

Follow-ups: Explain Unicode normalization, casefold, UTF-8 and regex escaping. Coding prompt: implement a robust UTF-8 text audit function with tests.