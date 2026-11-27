def nonnegative(value):
    return max(0, value)


def inside(value, lo, hi):
    return lo <= value < hi


def first_difference(actual, expected):
    for i, (a, b) in enumerate(zip(actual, expected)):
        if a != b:
            return i
    return None if len(actual) == len(expected) else min(len(actual), len(expected))


def failures(rows):
    return [name for name, actual, expected in rows if actual != expected]


if __name__ == "__main__":
    print(nonnegative(*[-3]))
