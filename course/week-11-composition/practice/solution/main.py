def loan_days(kind):
    return {"book": 14, "magazine": 3, "reference": 0}[kind]


def late_fee(kind, days):
    return 0 if kind == "reference" else max(0, days - loan_days(kind)) * 2


def titles(catalog, codes):
    return [catalog.get(code) for code in codes]


def lendable(items):
    return sorted(code for code, kind in items if loan_days(kind) > 0)


if __name__ == "__main__":
    print(loan_days(*["book"]))
