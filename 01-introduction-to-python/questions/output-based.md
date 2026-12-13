# Output-Based Questions — Chapter 01

Predict the output before running each snippet. Explain the indentation and execution path.

## Question 1

```python
print("start")
if 2 > 1:
    print("inside")
print("end")
```

## Question 2

```python
def main():
    print("main called")

print("module loaded")

if __name__ == "__main__":
    main()
```

What happens when this file is run directly? What changes when it is imported by another module?

## Question 3

```python
message = "hello"

def show():
    print(message)

show()
```

## Question 4

```python
import platform
print(platform.python_implementation())
```

Will the exact output be identical on every Python implementation? Explain.

## Question 5

```python
if False:
    print("A")
else:
    print("B")
print("C")
```
