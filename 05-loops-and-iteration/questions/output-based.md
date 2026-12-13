# Output Based
```python
for n in range(3):
    if n == 1:
        break
else:
    print('exhausted')
print('done')
```
Output: `done`. break exits the loop and suppresses its else suite.