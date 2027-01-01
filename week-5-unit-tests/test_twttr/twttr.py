def main():
    """Prompt user for input and print the text with vowels removed."""
    text = input("Input: ")
    print(shorten(text))


def shorten(word):
    """Return input string with all vowels removed (case-insensitive)."""
    vowels = ["A", "E", "I", "O", "U",
            "a", "e", "i", "o", "u"]
    output = []

    for letters in word:
        if letters not in vowels:
            output.append(letters)

    return "".join(output)


if __name__ == "__main__":
    main()

