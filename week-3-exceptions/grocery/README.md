## [Grocery List](https://cs50.harvard.edu/python/psets/3/grocery/)

```python
# Empty dictionary to store items
grocery_list = {}

# Read user's inputted items until ctrl+d/ctrl+z
while True:
    try:
        item = input().upper()
        grocery_list[item] = grocery_list.get(item, 0) + 1
    except EOFError:
        break

# Display count of each item sorted alphabetically
for item in sorted(grocery_list):
    print(grocery_list[item], item)
```
