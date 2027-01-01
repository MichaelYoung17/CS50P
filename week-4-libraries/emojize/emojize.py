import emoji

# Prompt user for text emoji alias (e.g. :smile_cat:)
prompt = input("Input: ")

# Display converted alias using full alias set
print("Output:", emoji.emojize(prompt, language="alias"))
