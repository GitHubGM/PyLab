class Device:
    def __init__(self, name, serial):
        self.name, self.serial = name, serial

    def label(self):
        return f"{self.name}-{self.serial}"


class Counter:
    def __init__(self, start):
        self.n = start

    def tick(self):
        self.n += 1
        return self.n


def device_label(name, serial):
    device = Device(name, serial)
    return device.label()


def ticks(start, steps):
    counter = Counter(start)
    return [counter.tick() for _ in range(steps)]


def two_counters(start, turns):
    a, b = Counter(start), Counter(start)
    for turn in turns:
        (a if turn == "A" else b).tick()
    return [a.n, b.n]


def ledger_trace(start, changes):
    counter = Counter(start)
    out = []
    for delta in changes:
        counter.n += delta
        out.append(counter.n)
    return out


if __name__ == "__main__":
    print(device_label(*["meter", 2]))
