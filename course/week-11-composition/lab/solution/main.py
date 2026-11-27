class Item:
    def __init__(self):
        self.out = False

    def lendable(self):
        return True


class Reference(Item):
    def lendable(self):
        return False


class Desk:
    def __init__(self, catalog):
        self.items = {
            k: (Item() if kind == "book" else Reference())
            for k, kind in catalog.items()
        }

    def apply(self, action, code):
        item = self.items.get(code)
        if item is None or not item.lendable() or item.out == (action == "borrow"):
            return False
        item.out = action == "borrow"
        return True


def replay(catalog, actions):
    desk = Desk(catalog)
    return desk, [desk.apply(action, code) for action, code in actions]


def events(catalog, actions):
    return replay(catalog, actions)[1]


def available(catalog, actions):
    desk, _ = replay(catalog, actions)
    return sorted(k for k, v in desk.items.items() if v.lendable() and not v.out)


def outstanding(catalog, actions):
    desk, _ = replay(catalog, actions)
    return sum(item.out for item in desk.items.values())


if __name__ == "__main__":
    print(events(*[{"a": "book"}, [["borrow", "a"], ["borrow", "a"]]]))
