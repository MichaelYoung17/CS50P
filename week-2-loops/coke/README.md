## [Coke Machine](https://cs50.harvard.edu/python/psets/2/coke/)

```python
# Declare variables for price and valid coins
amount_due = 50
valid_coins = [25, 10, 5]

# Loop through amount due until met or exceeded
while amount_due > 0:
    print(f"Amount due: {amount_due}")
    coin = int(input("Insert coin: "))
    if coin in valid_coins:
        amount_due -= coin

# Determine change if overpaid
if amount_due < 0:
    change = -amount_due
else:
    change = 0

print(f"Change owed: {change}")
```
