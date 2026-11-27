import math


def whole_boxes(items, capacity):
    return math.ceil(items / capacity)


def requirement(name, version):
    return f"{name}=={version}"


def manifest(pins):
    return "\n".join(requirement(k, pins[k]) for k in sorted(pins))


def rich_label(parts):
    from rich.text import Text

    return Text(" ".join(parts)).plain


if __name__ == "__main__":
    print(whole_boxes(*[9, 4]))
