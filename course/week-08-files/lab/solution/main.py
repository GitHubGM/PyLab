def records(text):
    result = []
    for line in text.splitlines():
        tag, sep, message = line.strip().partition(" ")
        if tag in ("INFO", "WARN", "ERROR") and sep and message.strip():
            result.append((tag, message.strip()))
    return result


def levels(text):
    out = {}
    for level, message in records(text):
        out[level] = out.get(level, 0) + 1
    return out


def messages(text, level):
    return [message for tag, message in records(text) if tag == level]


def quality(text):
    valid = len(records(text))
    return [valid, sum(bool(line.strip()) for line in text.splitlines()) - valid]


if __name__ == "__main__":
    print(levels(*["INFO start\nWARN slow"]))
