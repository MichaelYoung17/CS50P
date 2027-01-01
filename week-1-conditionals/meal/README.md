## [Meal Time](https://cs50.harvard.edu/python/psets/1/meal/)

```python
def main():
    """Prompt the user for time (24-hr clock) and display the corresponding meal."""
    time = input("What time is it? ").strip()
    if 7.0 <= convert(time) <= 8.0:
        print("Breakfast time")
    elif 12.0 <= convert(time) <= 13.0:
        print("Lunch time")
    elif 18.0 <= convert(time) <= 19.0:
        print("Dinner time")


def convert(time):
    """Convert user's time string into a float."""
    hours, minutes = time.split(":")
    hours = float(hours)
    minutes = float(minutes) * 1 / 60
    return float(hours + minutes)


if __name__ == "__main__":
    main()
```
