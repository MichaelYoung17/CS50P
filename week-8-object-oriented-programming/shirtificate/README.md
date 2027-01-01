## [CS50 Shirtificate](https://cs50.harvard.edu/python/psets/8/shirtificate/)

```python
from fpdf import FPDF


def main():
    """Prompt user for name and create shirtificate.pdf."""
    name = input("Name: ").strip()
    if not name:
        print("No name entered, exiting.")
        return

    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.add_page()
    pdf.set_auto_page_break(auto=False)

    pdf.set_font("Helvetica", "B", 40)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 40, "CS50 Shirtificate", align="C", ln=True)

    shirt_width = 180
    page_width = 210
    x = (page_width - shirt_width) / 2
    pdf.image("shirtificate.png", x=x, y=70, w=shirt_width)

    pdf.set_font("Helvetica", "B", 28)
    pdf.set_text_color(255, 255, 255)
    pdf.cell(0, 180, f"{name} took CS50", align="C", ln=True)

    pdf.output("shirtificate.pdf")
    print("shirtificate.pdf created successfully.")


if __name__ == "__main__":
    main()
```

