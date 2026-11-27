def inventory(opening, movements):
    stock = opening.copy()
    for code, change in movements:
        value = stock.get(code, 0) + change
        if value >= 0:
            stock[code] = value
    return stock


def reorder(stock, minimum):
    return sorted(code for code, qty in stock.items() if qty < minimum)


def worth(stock, prices):
    return sum(qty * prices.get(code, 0) for code, qty in stock.items())


if __name__ == "__main__":
    print(inventory(*[{"a": 2}, [["a", -1], ["b", 3]]]))
