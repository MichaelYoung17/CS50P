## [Re-requesting a Vanity Plate](https://cs50.harvard.edu/python/psets/5/test_plates/)

### plates.py

```python
def main():
    """Prompt user for license plate to determine whether it is valid."""
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    """Return True if string meets all license plate rules."""
    return valid_letters(s) and valid_length(s) and valid_numbers(s) and valid_punctuation(s)


def valid_letters(s):
    """Return True if string starts with two letters."""
    return s[:2].isalpha()


def valid_length(s):
    """Return True if string length is 2-6 characters."""
    return 2 <= len(s) <= 6


def valid_numbers(s):
    """
    Return True if all criteria met:

    1. Numbers appear only after letters.
    2. First number cannot be zero.
    3. Letters cannot appear after numbers have started.
    """
    starts_with_number = False
    for characters in s:
        if characters.isdigit():
            if not starts_with_number and characters == '0':
                return False
            starts_with_number = True
        elif starts_with_number and characters.isalpha():
            return False
    return True


def valid_punctuation(s):
    """Return true if all characters are alphanumeric (e.g. no period, space, or punctuation)."""
    return all(characters.isalnum() for characters in s)


if __name__ == "__main__":
    main()
```

### test_plates.py

```python
from plates import is_valid

def test_is_valid():
    assert is_valid("CS50") == True
    assert is_valid("ECTO88") == True
    assert is_valid("NRVOUS") == True
    assert is_valid("CS05") == False
    assert is_valid("50") == False
    assert is_valid("CS50P") == False
    assert is_valid("PI3.14") == False
    assert is_valid("H") == False
    assert is_valid("OUTATIME") == False
```
