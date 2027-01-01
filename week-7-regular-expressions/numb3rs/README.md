## [NUMB3RS](https://cs50.harvard.edu/python/psets/7/numb3rs/)

### numb3rs.py

```python
import re

def main():
    print(validate(input("IPv4 Address: ").strip()))

def validate(IP):
    """Return True if IP address is a valid IPv4 address."""
    pattern = r"^(25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})\." \
            r"(25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})\." \
            r"(25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})\." \
            r"(25[0-5]|2[0-4][0-9]|1?[0-9]{1,2})$"
    if not re.fullmatch(pattern, IP):
        return False
    return True

if __name__ == "__main__":
    main()
```

### test_numb3rs.py

```python
from numb3rs import validate


def test_validate():
    assert validate("0.0.0.0") == True
    assert validate("127.0.0.1") ==  True
    assert validate("255.255.255.255") ==  True

    assert validate("512.512.512.512") ==  False
    assert validate("1.2.3.1000") ==  False
    assert validate("192.168.001.1") ==  False
    assert validate("cat") ==  False
```
