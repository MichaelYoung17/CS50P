## [CS50 P-Shirt](https://cs50.harvard.edu/python/psets/6/shirt/)

```python
import sys
from PIL import Image, ImageOps

# Validate command-line arguments
if len(sys.argv) < 3:
    sys.exit("Too few command-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many command-line arguments")

input_file, output_file = sys.argv[1], sys.argv[2]
valid_exts = (".jpg", ".jpeg", ".png")

# Check that input and output have valid extensions
if not input_file.lower().endswith(valid_exts):
    sys.exit("Invalid input")
if not output_file.lower().endswith(valid_exts):
    sys.exit("Invalid output")

# Ensure input and output extensions match
input_ext = input_file.lower().split(".")[-1]
output_ext = output_file.lower().split(".")[-1]
if input_ext != output_ext:
    sys.exit("Input and output have different extensions")

# Open input image, resize/crop, overlay shirt, save output
try:
    shirt = Image.open("shirt.png")
    with Image.open(input_file) as photo:
        photo = ImageOps.fit(photo, shirt.size)
        photo.paste(shirt, (0, 0), shirt)
        photo.save(output_file)
except FileNotFoundError:
    sys.exit(f"Could not read {input_file}")
```
