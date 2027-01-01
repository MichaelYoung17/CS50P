## [camelCase](https://cs50.harvard.edu/python/psets/2/camel/)

```python
# Prompt the user to input camel case text and remove whitespace
camel_case = input("camelCase: ").strip()
# Display snake case text to the terminal without an additional line
print("snake_case: ", end="")

# Loop through user's input and insert an underscore before capitalized letters
for letter in camel_case:
    if letter.islower():
        print(letter, end="")
    else:
        print("_" + letter.lower(), end="")
```
