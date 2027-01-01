## [Response Validation](https://cs50.harvard.edu/python/psets/7/response/)

```python
import validators


def main():
    email = input("What's your email address? ").strip()
    print(validate(email))


def validate(address: str) -> str:
    """Return 'Valid' if email address is in a valid format, else 'Invalid'."""
    return "Valid" if validators.email(address) else "Invalid"


if __name__ == "__main__":
    main()
```
