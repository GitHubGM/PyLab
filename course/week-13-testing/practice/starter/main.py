def nonnegative(value):
    """Return value unchanged when nonnegative and zero otherwise. Use a test on each side of zero to guide the repair."""
    return None


def inside(value, lo, hi):
    """Return True exactly when lo is less than or equal to value and value is strictly less than hi. Endpoints can coincide."""
    return None


def first_difference(actual, expected):
    """Return the first index at which lists disagree. If one is a proper prefix of the other, return the shorter length. Return None for equal lists."""
    return None


def failures(rows):
    """Each row is [name, actual, expected]. Return names of failed comparisons in order using ordinary Python equality. Duplicate names remain separate."""
    return None


if __name__ == "__main__":
    print(nonnegative(*[-3]))
