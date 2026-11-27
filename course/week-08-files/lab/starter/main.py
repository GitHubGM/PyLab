def records(text):
    result = []
    for line in text.splitlines():
        tag, sep, message = line.strip().partition(" ")
        if tag in ("INFO", "WARN", "ERROR") and sep and message.strip():
            result.append((tag, message.strip()))
    return result


def levels(text):
    """Return a dictionary counting valid events by level. Include only observed levels. Level names are case-sensitive."""
    return None


def messages(text, level):
    """Return messages from valid records matching level exactly. Preserve embedded spaces inside a message."""
    return None


def quality(text):
    """Return [valid count, invalid count] over nonblank physical lines. Blank lines contribute to neither count."""
    return None


if __name__ == "__main__":
    print(levels(*["INFO start\nWARN slow"]))
