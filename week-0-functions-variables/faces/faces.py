def main():
    print(emotify(input()))


def emotify(emoticon):
    """Convert :) and :( into their corresponding emojis."""
    return emoticon.replace(":)", "🙂").replace(":(", "🙁")


main()
