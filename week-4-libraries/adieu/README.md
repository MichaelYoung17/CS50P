## [Adieu, Adieu](https://cs50.harvard.edu/python/psets/4/adieu/#adieu-adieu)

```python
import inflect

p = inflect.engine()
names = []

# Prompt for names until user triggers EOF (ctrl+d/ctrl+z)
while True:
    try:
        name = input("Name: ").strip()
        names.append(name)
    except EOFError:
        print()
        print("Adieu, adieu, to", p.join(names))
        break
```
