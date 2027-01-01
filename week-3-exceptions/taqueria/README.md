## [Felipe’s Taqueria](https://cs50.harvard.edu/python/psets/3/taqueria/)

```python
# Dictionary of Felipe’s Taqueria's menu with prices
menu = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

# Initialize running total
total = 0

# Loop to take user's order repeatedly
while True:
    try:
        item = input("Item: ").title().strip()
        if item in menu:
            total += menu[item]
            print(f"Total: ${total:.2f}")
    except EOFError:
        break
```
