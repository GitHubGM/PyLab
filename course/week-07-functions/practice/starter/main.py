def scaled(amount, rate=1):
    """Return amount multiplied by rate. When the caller omits rate, keep the original amount."""
    return None


def clamp(value, low, high):
    """Return value restricted to the closed interval from low to high. Inputs always satisfy low less than or equal to high."""
    return None


def nested_sum(value):
    """A value is an integer or a list of values of the same recursive shape. Return the sum of every integer leaf. An empty list contributes zero."""
    return None


def add_entry(entries, value):
    """Return a fresh list containing all entries followed by value. Calling the helper must leave the input list available in its previous state."""
    return None


if __name__ == "__main__":
    print(scaled(*[7]))
