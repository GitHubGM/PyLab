def exchange(amount, rate=1):
    """Return amount times the exchange rate. The default rate is one, including when amount is zero."""
    return None


def allowance(amounts, limit):
    """Return the smaller of the nonnegative limit and the sum of nonnegative claim amounts. An empty claim returns zero."""
    return None


def category_totals(entries):
    """Each entry is [category, amount]. Sum amounts by category and return a dictionary, preserving categories whose final total is zero. Refund amounts can be negative."""
    return None


if __name__ == "__main__":
    print(exchange(*[12, 2]))
