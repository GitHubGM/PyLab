def inventory(opening, movements):
    """Return a dictionary of final quantities. Each movement is [code, signed change]. Absent codes start at zero. Ignore changes that would give a negative balance. Accepted zero balances are retained."""
    return None


def reorder(stock, minimum):
    """Return the sorted codes whose quantity is strictly below minimum. Equality satisfies the stock requirement."""
    return None


def worth(stock, prices):
    """Return the sum of quantity times unit price over stock codes, treating an absent price as zero. Extra prices do not create stock."""
    return None


if __name__ == "__main__":
    print(inventory(*[{"a": 2}, [["a", -1], ["b", 3]]]))
