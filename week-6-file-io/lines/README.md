## [Lines of Code](https://cs50.harvard.edu/python/psets/6/lines/)

```python
import sys

# Validate command-line arguments
if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

file_path = sys.argv[1]

# Ensure the file has a .py extension
if not file_path.endswith(".py"):
    sys.exit("Not a Python file")

# Count lines of code (excluding comments and blank lines)
try:
    with open(file_path) as file:
        code_lines = sum(
            1 for line in file 
            if line.strip() and not line.lstrip().startswith("#"))
        print(code_lines)
except FileNotFoundError:
    sys.exit("File does not exist")
```
