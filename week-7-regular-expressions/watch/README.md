## [Watch on YouTube](https://cs50.harvard.edu/python/psets/7/watch/)

```python
import re


def main():
    print(parse(input("HTML: ")))


def parse(s):
    """Return the short youtu.be URL from an iframe src, or None if missing."""
    pattern = r'<iframe src=\"https?://(?:www\.)?youtube\.com/embed/([\w]+)\"></iframe>'
    match = re.search(pattern, s)
    if not match:
        return None
    video_id = match.group(1)
    return f"https://youtu.be/{video_id}"


if __name__ == "__main__":
    main()
```
