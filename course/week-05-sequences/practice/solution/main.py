def prefix(values, n):
    return values[:n]


def passing(scores, cutoff):
    return [s for s in scores if s >= cutoff]


def changes(values):
    return [values[i] - values[i - 1] for i in range(1, len(values))]


def pair_totals(rows):
    return [a + b for a, b in rows]


if __name__ == "__main__":
    print(prefix(*[[2, 4, 6], 2]))
