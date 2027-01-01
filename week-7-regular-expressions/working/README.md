## [Working 9 to 5](https://cs50.harvard.edu/python/psets/7/working/)

### working.py

```python
import re

def main():
    """Prompt user for hours and print them in 24-hour format."""
    print(convert(input("Hours: ")))

def convert(s):
    """Convert 'h AM/PM to h PM/AM' string to 24-hrs, or raise ValueError."""
    pattern = (
        r"^(\d{1,2})(?::(\d{2}))?\s+(AM|PM)\s+to\s+"
        r"(\d{1,2})(?::(\d{2}))?\s+(AM|PM)$"
    )
    match = re.match(pattern, s)
    if not match:
        raise ValueError
    h1, m1, p1, h2, m2, p2 = match.groups()
    t1 = to_24h(int(h1), int(m1 or 0), p1)
    t2 = to_24h(int(h2), int(m2 or 0), p2)
    return f"{t1} to {t2}"

def to_24h(hour, minute, period):
    """Return hour:minute in 24-hour format, validating hour/minute ranges."""
    if not (1 <= hour <= 12):
        raise ValueError
    if not (0 <= minute < 60):
        raise ValueError
    if period == "AM":
        hour = 0 if hour == 12 else hour
    else:
        hour = 12 if hour == 12 else hour + 12
    return f"{hour:02}:{minute:02}"

if __name__ == "__main__":
    main()
```

### test_working.py

```python
import pytest
from working import convert


def test_convert():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("10 AM to 8:50 PM") == "10:00 to 20:50"
    assert convert("10:30 PM to 8 AM") == "22:30 to 08:00"

    with pytest.raises(ValueError):
        convert("9:60 AM to 5:60 PM")
    with pytest.raises(ValueError):
        convert("9 AM - 5 PM")
    with pytest.raises(ValueError):
        convert("09:00 AM - 17:00 PM")
```
