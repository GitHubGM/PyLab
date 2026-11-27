def exchange(amount, rate=1):
    return amount * rate


def allowance(amounts, limit):
    return min(sum(amounts), limit)


def category_totals(entries):
    out = {}
    for category, amount in entries:
        out[category] = out.get(category, 0) + amount
    return out


if __name__ == "__main__":
    print(exchange(*[12, 2]))
