class ValueErrorForNathan(ValueError):
    pass

def includes_todo(text):
    if text == "":
        raise ValueErrorForNathan("Text should not be empty!")
    return "#todo" in text
