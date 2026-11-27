def closing(start, actions):
    """Run the account from start through [operation, amount] pairs and return its final balance. Operation is deposit or withdraw."""
    return None


def decisions(start, actions):
    """Return one boolean per attempted operation, in order. A withdrawal of exactly the available balance succeeds."""
    return None


def balances(start, actions):
    """Return balances after accepted operations only. Exclude the opening balance and every rejected operation."""
    return None


if __name__ == "__main__":
    print(closing(*[10, [["deposit", 5], ["withdraw", 4]]]))
