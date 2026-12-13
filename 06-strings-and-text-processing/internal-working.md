# Internal Working — Strings and Text Processing

`str` is an immutable sequence of Unicode code points. `len()` counts code points, not grapheme clusters perceived by a user. A displayed symbol may contain multiple code points, such as a base character plus a combining mark or a multi-code-point emoji sequence.

Encoding converts text (`str`) into bytes using a character encoding. Decoding converts bytes into text. UTF-8 is widely interoperable, but file and network boundaries should make encoding assumptions explicit. Invalid byte sequences can raise `UnicodeDecodeError`.

String operations create new strings because strings are immutable. For assembling fragments, `str.join()` is generally clear and efficient. Use raw string literals for regex patterns; prefer ordinary string methods when regex adds no value.

References: [Text sequence type](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str), [Unicode HOWTO](https://docs.python.org/3/howto/unicode.html), [re](https://docs.python.org/3/library/re.html).