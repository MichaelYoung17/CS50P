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
