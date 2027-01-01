import re


def main():
    print(count(input("Text: ")))


def count(s: str) -> int:
    """Return the number of times 'um' or 'UM' appears as a single word."""
    return len(re.findall(r"\bum\b", s, re.IGNORECASE))


if __name__ == "__main__":
    main()
