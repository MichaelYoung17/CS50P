## [Little Professor](https://cs50.harvard.edu/python/psets/4/professor/)

```python
import random


def main():
    """Run the Little Professor program."""
    level = get_level()
    score = 0
    for problems in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        score += ask_problem(x, y)
    print(f"Score: {score}")


def get_level():
    """Prompt user for difficulty level [1, 2, or 3]."""
    while True:
        try:
            level = int(input("Level: "))
            if level in [1, 2, 3]:
                return level
        except ValueError:
            continue


def generate_integer(level):
    """Return a random non-negative integer with the given number of digits."""
    if level not in [1, 2, 3]:
        raise ValueError
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    elif level == 3:
        return random.randint(100, 999)


def ask_problem(x, y):
    """
    Prompt user to solve x + y.
    User gets up to 3 attempts.
    Returns True if solved, False otherwise.
    """
    answer = x + y
    for attempts in range(3):
        try:
            guess = int(input(f"{x} + {y} = "))
            if guess == answer:
                return True
            print("EEE")
        except ValueError:
            print("EEE")
    print(f"{x} + {y} = {answer}")
    return False


if __name__ == "__main__":
    main()
```
