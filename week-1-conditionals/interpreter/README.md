## [Math Interpreter](https://cs50.harvard.edu/python/psets/1/interpreter/)

```python
# Prompt the user for basic arithmetic and remove whitespace
expression = input("Expression ").strip()
# Separate string into a sequence of values
x, y, z = expression.split(" ")

# Convert user's string numbers into floats
num1 = float(x)
num2 = float(z)

# Calculate user's input
if y == "+":
    print(num1 + num2)
elif y == "-":
    print(num1 - num2)
elif y == "*":
    print(num1 * num2)
elif y == "/":
    print(num1 / num2)
```
