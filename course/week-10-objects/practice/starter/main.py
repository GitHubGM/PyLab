def device_label(name, serial):
    """Build a label combining name and serial with one hyphen. Model a device using an instance whose attributes describe each component."""
    return None


def ticks(start, steps):
    """Initialize a counter at start. Increment it once for each of the nonnegative number of steps. Return the values after each increment."""
    return None


def two_counters(start, turns):
    """Create two counters beginning at start. Each A or B in turns increments only its named counter. Return the two final values in A, B order."""
    return None


def ledger_trace(start, changes):
    """Track signed integer changes with a mutable counter-like object. Return the balance after each change. A zero change still produces an observation."""
    return None


if __name__ == "__main__":
    print(device_label(*["meter", 2]))
