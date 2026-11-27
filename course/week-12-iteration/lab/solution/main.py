def parse(tokens):
    for token in tokens:
        try:
            yield int(token)
        except ValueError:
            continue


def parsed(tokens):
    return list(parse(tokens))


def selected(tokens, low):
    return [x for x in parse(tokens) if x >= low]


def batches(tokens, low, size):
    group = []
    out = []
    for x in parse(tokens):
        if x >= low:
            group.append(x)
            if len(group) == size:
                out.append(group)
                group = []
    if group:
        out.append(group)
    return out


if __name__ == "__main__":
    print(parsed(*[["3", "x", "0"]]))
