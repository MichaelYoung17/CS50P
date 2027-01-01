## [Guessing Game](https://cs50.harvard.edu/python/psets/4/game/)

```python
import random

# Prompt user to select a valid difficulty level
while True:
    try:
        level = int(input("Level: "))
        if level > 0:
            break
    except ValueError:
        continue

# Assign random number within selected level
x = random.randint(1, level)

# Loop through guessing game until user is correct
while True:
    try:
        guess = int(input("Guess: "))
        if guess <= 0:
            continue
    except ValueError:
        continue
    if guess < x:
        print("Too small!")
    elif guess > x:
        print("Too large!")
    else:
        print("Just right!")
        break
```
