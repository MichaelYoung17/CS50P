## [Back to the Bank](https://cs50.harvard.edu/python/psets/5/test_bank/)

### bank.py

```python
def main():
    """Prompt user for a greeting and print the corresponding payout."""
    greeting = input("Greeting: ")
    print(value(greeting))


def value(greeting):
    """
    Determine payout based on the user's greeting.

    - 0 if the greeting starts with "hello" (case-insensitive)
    - 20 if it starts with "h" but not "hello"
    - 100 otherwise
    """
    greeting = greeting.lower().strip()

    if greeting.startswith("hello"):
        return 0
    elif greeting.startswith("h"):
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()
```

### test_bank.py

```python
from bank import value

def test_value():
    assert value("Hello Newman.") == 0
    assert value("How's life on the red planet?") == 20
    assert value("No soup for you!") == 100
```
