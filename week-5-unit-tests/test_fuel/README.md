## [Refueling](https://cs50.harvard.edu/python/psets/5/test_fuel/)

### fuel.py

```python
def main():
    """Prompt user for fraction and display corresponding gauge reading."""
    fraction = input("Fraction: ")
    percentage = convert(fraction)
    print(gauge(percentage))


def convert(fraction):
    """Reject impossible fractions and division by zero."""
    try:
        x_str, y_str = fraction.split("/")
        x = int(x_str)
        y = int(y_str)
    except Exception:
        raise ValueError

    if y == 0:
        raise ZeroDivisionError

    if x < 0 or y < 0 or x > y:
        raise ValueError

    return round((x / y) * 100)


def gauge(percentage):
    """Convert to percentage and display gauge reading."""
    if percentage <= 1:
        return "E"
    if percentage >= 99:
        return "F"
    return f"{percentage}%"


if __name__ == "__main__":
    main()
```

### test_fuel.py

```python
from fuel import convert, gauge
import pytest


def test_convert():
    assert convert("1/2") == 50
    assert convert("2/3") == 67
    assert convert("3/4") == 75


    with pytest.raises(ValueError):
        convert("peanut butter/jelly")
    with pytest.raises(ValueError):
        convert("1/-4")
    with pytest.raises(ValueError):
        convert("-4/1")
    with pytest.raises(ValueError):
        convert("1/")
    with pytest.raises(ValueError):
        convert("/4")


    with pytest.raises(ZeroDivisionError):
        convert("1/0")


def test_gauge():
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(2) == "2%"
    assert gauge(50) == "50%"
    assert gauge(75) == "75%"
    assert gauge(99) == "F"
    assert gauge(100) == "F"
```
