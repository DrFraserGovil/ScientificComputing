import emoji

symbol = "\U0001F44D"
if emoji.get_emoji_regexp().fullmatch(symbol):
    print("Python is", symbol)
