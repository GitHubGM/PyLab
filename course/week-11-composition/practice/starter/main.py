def loan_days(kind):
    """Return 14 for a book, 3 for a magazine and zero for reference material. Kind is one of book, magazine or reference."""
    return None


def late_fee(kind, days):
    """Return the late fee after days since checkout. Book and magazine charge two units per day beyond their loan period, reference items have zero fee. Days are nonnegative."""
    return None


def titles(catalog, codes):
    """Return the title for each requested code using the supplied catalogue mapping. Use None when the code is absent. Preserve request order."""
    return None


def lendable(items):
    """Given [code, kind] rows with unique codes, return sorted codes whose loan duration is positive."""
    return None


if __name__ == "__main__":
    print(loan_days(*["book"]))
