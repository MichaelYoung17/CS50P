## [Seasons of Love](https://cs50.harvard.edu/python/psets/8/seasons/)

### seasons.py

```python
import sys
from datetime import date, datetime
import inflect

p = inflect.engine()


def main():
    """Prompt user for date of birth, then print age in minutes in words."""
    dob_str = input("Date of Birth (YYYY-MM-DD): ")
    dob = validate_dob(dob_str)
    minutes = calculate_minutes(dob, date.today())
    print(minutes_to_words(minutes))


def validate_dob(dob_str):
    """Return date object if valid YYYY-MM-DD, else exit."""
    try:
        return datetime.strptime(dob_str, "%Y-%m-%d").date()
    except ValueError:
        sys.exit("Invalid date")


def calculate_minutes(birth_date, today):
    """Return total minutes between two dates."""
    return (today - birth_date).days * 24 * 60


def minutes_to_words(minutes):
    """Convert minutes to capitalized English words."""
    return f"{p.number_to_words(minutes, andword='').capitalize()} minutes"


if __name__ == "__main__":
    main()
```

### test_seasons.py

```python
from seasons import minutes_to_words


def test_minutes_to_words():
    assert minutes_to_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
    assert minutes_to_words(1051200) == "One million, fifty-one thousand, two hundred minutes"
```

