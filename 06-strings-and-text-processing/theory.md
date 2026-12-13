# Chapter 06 — Strings and Text Processing

## Unicode strings
str is immutable Unicode text. Indexing and len operate on code points, not user-perceived grapheme clusters. One displayed character may consist of multiple code points.

## Literals, indexing and methods
Use single, double or triple-quoted literals. Indexing is zero-based; negative indices count from the end. Slices exclude the stop position. Useful methods include strip, split, join, replace, find, startswith, endswith, lower and casefold.

## Formatting
f-strings provide readable interpolation and format specifications. Use join to assemble many string fragments.

## Text and bytes
str is text; bytes is a sequence of byte values. encode converts text to bytes; decode converts bytes to text. Specify encodings at I/O boundaries; UTF-8 is a common interoperable choice.

## Regular expressions
The re module supports pattern matching. Use raw string literals for regex patterns and fullmatch when the entire input must satisfy a pattern. Prefer simple string methods where regex adds no value.

## Example
```python
text = "café"
encoded = text.encode("utf-8")
print(encoded)
print(encoded.decode("utf-8"))
```
Output: `b'caf\\xc3\\xa9'` and `café`.

Further reading: [Unicode HOWTO](https://docs.python.org/3/howto/unicode.html), [str](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str), [re](https://docs.python.org/3/library/re.html).