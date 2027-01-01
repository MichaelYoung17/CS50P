## [Regular, um, Expressions](https://cs50.harvard.edu/python/psets/7/um/)

### um.py

```python
import re


def main():
    print(count(input("Text: ")))


def count(s: str) -> int:
    """Return the number of times 'um' or 'UM' appears as a single word."""
    return len(re.findall(r"\bum\b", s, re.IGNORECASE))


if __name__ == "__main__":
    main()
```

### test_um.py

```python
from um import count


def test_count():
    assert count("hello world") == 0
    assert count("um") == 1
    assert count("um?") == 1
    assert count("Um, thanks for the album.") == 1
    assert count("Um, thanks, um...") == 2
    assert count("Um, this is, um, CS, um, 50.") == 3
```
