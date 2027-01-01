## [Scourgify](https://cs50.harvard.edu/python/psets/6/scourgify/)

```python
import sys
import csv

# Validate command-line arguments
if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

input_file, output_file = sys.argv[1], sys.argv[2]

# Ensure input is a CSV file
if not input_file.endswith(".csv"):
    sys.exit("Not a CSV file")

# Read input and write cleaned output
try:
    with open(input_file) as infile, open(output_file, "w", newline="") as outfile:
        reader = csv.DictReader(infile)
        writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
        writer.writeheader()
        for row in reader:
            last, first = row["name"].split(", ")
            writer.writerow({"first": first, "last": last, "house": row["house"]})
except FileNotFoundError:
    sys.exit(f"Could not read {input_file}")
```
