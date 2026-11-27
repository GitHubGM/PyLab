def take(values, n):
    """Use an iterator to return up to n values as a list. Nonnegative n can exceed the number of available values."""
    return None


def running(values):
    """Write a generator yielding the cumulative sum after each input. Return its materialized values through running."""
    return None


def shifted(values, offset):
    """Write a decorator that adds offset to the returned value of a function. Apply it to squaring and return the decorated results for all values."""
    return None


def neighbors(values):
    """Yield adjacent pairs without revisiting the source. Return a list of two-element lists through the adapter. Fewer than two values give no pairs."""
    return None


if __name__ == "__main__":
    print(take(*[[1, 2, 3], 2]))
