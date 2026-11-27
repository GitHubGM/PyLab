def invoice(units):
    if not units:
        return 0
    return 5 + 2 * min(10, units) + max(0, units - 10)
