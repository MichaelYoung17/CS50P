## [Fuel Gauge](https://cs50.harvard.edu/python/psets/3/fuel/)

```python
# Prompt user for fraction and display corresponding gauge reading
while True:
    try:
        x, y = input("Fraction: ").split("/")
        x = int(x)
        y = int(y)

        # Reject impossible fractions and division by zero
        if y == 0:
            raise ZeroDivisionError
        if x < 0 or y < 0 or x > y:
            continue

        # Convert to percentage and display gauge reading
        fraction = x / y
        if 0 <= fraction <= 0.01:
            print("E")
        elif 0.99 <= fraction <= 1:
            print("F")
        else:
            print(f"{round(fraction * 100)}%")
        break
    except (ValueError, ZeroDivisionError):
        pass
```
