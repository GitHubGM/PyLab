def scale(values, factor):
    """Use NumPy to multiply every numeric value by factor. Return a JSON-friendly list in input order."""
    return None


def numeric(values):
    """Convert numeric strings and numbers to floats. Skip missing, unparseable and nonfinite values. Retain order and zero. Inputs contain no booleans."""
    return None


def totals(rows):
    """Given valid [site, numeric reading] rows, return the sum for each site as a JSON-friendly dictionary. Preserve sites whose sum is zero."""
    return None


def spread(values):
    """Return [minimum, median, maximum] for a nonempty list of finite numbers, using the arithmetic midpoint for an even-length median. Return an empty list if there are no observations."""
    return None


if __name__ == "__main__":
    print(scale(*[[2, -1], 3]))
