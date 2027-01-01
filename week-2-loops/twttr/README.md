## [Just setting up my twttr](https://cs50.harvard.edu/python/psets/2/twttr/)

```python
# Declare variable containing uppercase and lowercase vowels
vowels = ["A", "E", "I", "O", "U",
        "a", "e", "i", "o", "u"]

# Prompt user for input
text = input("Input: ")

# Remove vowels from the user's text
for letters in text:
    if letters not in vowels:
        print(letters, end="")
```
