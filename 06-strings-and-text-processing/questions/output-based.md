# Output Based
```python
text = '  café  '
clean = text.strip()
encoded = clean.encode('utf-8')
print(clean)
print(encoded)
print(encoded.decode('utf-8'))
```
Output is the cleaned text, its UTF-8 bytes representation, then the decoded text. UTF-8 encodes é using multiple bytes.