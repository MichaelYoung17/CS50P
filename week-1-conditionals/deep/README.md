## [Deep Thought](https://cs50.harvard.edu/python/psets/1/deep/)

```python
# Force the user's text to be lowercase and remove whitespace
answer = (
    input("What is the Answer to the Great Question of Life, the Universe and Everything? "
    )
    .lower()
    .strip()
)

# Accepted variations of "42"
meaning_of_life = ["42", "forty two", "forty-two"]

# Check if the user's input matches accepted variations of "42"
if answer in meaning_of_life:
    print("Yes")
else:
    print("No")
```
