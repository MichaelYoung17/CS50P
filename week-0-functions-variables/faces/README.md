## [Making Faces](https://cs50.harvard.edu/python/psets/0/faces/)

```python
def main():
    print(emotify(input()))


def emotify(emoticon):
    """Convert :) and :( into their corresponding emojis."""
    return emoticon.replace(":)", "🙂").replace(":(", "🙁")


main()
```
