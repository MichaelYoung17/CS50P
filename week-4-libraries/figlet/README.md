## [Frank, Ian and Glen’s Letters](https://cs50.harvard.edu/python/psets/4/figlet/)

```python
import random
import sys
from pyfiglet import Figlet

# Initialize Figlet module and load fonts
figlet = Figlet()
fonts = figlet.getFonts()

# Handle command line arguments: zero = random font; two = user-specified font
if len(sys.argv) == 1:
    font = random.choice(fonts)
elif len(sys.argv) == 3:
    if sys.argv[1] not in ("-f", "--font") or sys.argv[2] not in fonts:
        sys.exit("Invalid usage")
    font = sys.argv[2]
else:
    sys.exit("Invalid usage")

# Apply chosen font
figlet.setFont(font=font)

# Prompt for text input
text = input("Input: ")

# Output ASCII text on new line
print("Output:\n" + figlet.renderText(text))
```
