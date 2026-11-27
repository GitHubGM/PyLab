def rotate(text, shift):
    abc = "abcdefghijklmnopqrstuvwxyz"
    out = ""
    for ch in text:
        out += abc[(abc.index(ch) + shift) % 26] if ch in abc else ch
    return out


def decode(text, shift):
    return rotate(text, -shift)


def changed(text, shift):
    count = 0
    for ch in text:
        if rotate(ch, shift) != ch:
            count += 1
    return count


if __name__ == "__main__":
    print(rotate(*["z!", 1]))
