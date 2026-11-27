def readings(keys, replies):
    """Return one value per request. Resolve a key from SQLite if it is present. Otherwise consult the fake transport and cache a successful result."""
    return None


def fetch_count(keys, replies):
    """Return the total number of transport calls across all keys. Each cache miss counts, regardless of the returned status."""
    return None


def cached(keys, replies):
    """Return a dictionary of the final cached station values. Only successful replies for requested keys may appear."""
    return None


if __name__ == "__main__":
    print(readings(*[["a", "a"], {"a": [[200, 0]]}]))
