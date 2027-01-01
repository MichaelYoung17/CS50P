## [File Extensions](https://cs50.harvard.edu/python/psets/1/extensions/)

```python
# Get the file extension from user input
file = input("File name: ").strip().lower().split(".")[-1]

# Determine media type by file extension
match file:
    case "gif":
        print("image/gif")
    case "jpg":
        print("image/jpeg")
    case "jpeg":
        print("image/jpeg")
    case "png":
        print("image/png")
    case "pdf":
        print("application/pdf")
    case "txt":
        print("text/plain")
    case "zip":
        print("application/zip")
    case _:
        print("application/octet-stream")
```
