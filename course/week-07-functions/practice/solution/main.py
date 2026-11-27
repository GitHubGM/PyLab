def scaled(amount, rate=1):
    return amount * rate


def clamp(value, low, high):
    return min(high, max(low, value))


def nested_sum(value):
    if isinstance(value, int):
        return value
    return sum(nested_sum(item) for item in value)


def add_entry(entries, value):
    return entries + [value]


if __name__ == "__main__":
    print(scaled(*[7]))
