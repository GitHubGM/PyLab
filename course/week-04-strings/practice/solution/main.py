def badge(name):
    return name.strip().upper()


def suffix(text, size):
    return text[-size:] if size else ""


def vowels(text):
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count


def mask(text):
    return "*" * max(0, len(text) - 2) + text[-2:]


if __name__ == "__main__":
    print(badge(*[" ada "]))
