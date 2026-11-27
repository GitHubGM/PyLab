def usage(units):
    if units <= 10:
        return 2 * units
    return 20 + 3 * (units - 10)


def bill(units, waived):
    return usage(units) + (0 if waived else 5)


def band(units):
    if units == 0:
        return "idle"
    if units <= 10:
        return "standard"
    return "high"


if __name__ == "__main__":
    print(usage(*[6]))
