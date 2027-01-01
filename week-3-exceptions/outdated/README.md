## [Outdated](https://cs50.harvard.edu/python/psets/3/outdated/)

```python
# List of valid month names
months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

# Loop until user provides a valid date
while True:
    date = input("Date: ").strip()
    
    # Handle MM/DD/YYYY format
    if "/" in date:
        try:
            month, day, year = date.split("/")
            month = int(month)
            day = int(day)
            year = int(year)

            # Validate month and day range
            if 1 <= month <= 12 and 1 <= day <= 31:
                print(f"{year:04}-{month:02}-{day:02}")
                break
        except ValueError:
            pass

    # Handle text format (e.g. September 8, 1636)
    elif "," in date:
        try:
            month_day, year = date.split(",")
            month_day = month_day.strip()
            year = int(year.strip())

            # Split into month name and day number
            month, day = month_day.split()
            month = months.index(month) + 1
            day = int(day)

            # Validate month and day range
            if 1 <= month <= 12 and 1 <= day <= 31:
                print(f"{year:04}-{month:02}-{day:02}")
                break
        except (ValueError):
                pass
```
