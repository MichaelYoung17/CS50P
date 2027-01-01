## [Pizza Py](https://cs50.harvard.edu/python/psets/6/pizza/)

```python
import sys
import csv
from tabulate import tabulate

# Validate command-line arguments
if len(sys.argv) < 2:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 2:
    sys.exit("Too many command-line arguments")

file_path = sys.argv[1]

# Ensure the file has a .csv extension
if not file_path.endswith(".csv"):
    sys.exit("Not a CSV file")

# Read CSV and print as ASCII table
try:
    with open(file_path) as file:
        print(tabulate(csv.DictReader(file), headers="keys", tablefmt="grid"))
except FileNotFoundError:
    sys.exit("File does not exist")
```
