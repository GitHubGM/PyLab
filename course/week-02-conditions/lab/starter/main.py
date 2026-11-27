def usage(units):
    """For nonnegative units charge 2 per unit through 10 inclusive and 3 per additional unit. Return the numeric usage charge."""
    return None


def bill(units, waived):
    """Return usage charge plus a service fee of 5 unless waived is true. A zero-usage meter still owes the service fee when it is due."""
    return None


def band(units):
    """Return idle for zero units, standard for 1 through 10, and high for any larger nonnegative whole number."""
    return None


if __name__ == "__main__":
    print(usage(*[6]))
