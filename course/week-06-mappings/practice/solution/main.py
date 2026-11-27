def frequencies(labels):
    out = {}
    for label in labels:
        out[label] = out.get(label, 0) + 1
    return out


def shared(left, right):
    return sorted(set(left) & set(right))


def by_room(rows):
    out = {}
    for room, name in rows:
        out.setdefault(room, []).append(name)
    return out


def leaders(counts):
    if not counts:
        return []
    high = max(counts.values())
    return sorted(k for k, v in counts.items() if v == high)


if __name__ == "__main__":
    print(frequencies(*[["a", "a", "b"]]))
