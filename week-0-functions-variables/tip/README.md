## [Tip Calculator](https://cs50.harvard.edu/python/psets/0/tip/)

```python
def main():
    """Calculate and print the tip based on user input."""
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    """Convert a dollar string (e.g., "$50.00") to a float."""
    return float(d.replace('$', '').strip())


def percent_to_float(p):
    """Convert a percentage string (e.g., "15%") to a float (0.15)."""
    return float(p.replace('%', '').strip()) / 100


main()
```
