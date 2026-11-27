def events(catalog, actions):
    """Return booleans for all actions in order. Accept a borrow only for an available book and a return only for a checked-out book."""
    return None


def available(catalog, actions):
    """Return sorted codes for lendable books still available after all actions. Exclude reference items."""
    return None


def outstanding(catalog, actions):
    """Return the number of books currently checked out. Count final state, not the total number of successful borrow events."""
    return None


if __name__ == "__main__":
    print(events(*[{"a": "book"}, [["borrow", "a"], ["borrow", "a"]]]))
