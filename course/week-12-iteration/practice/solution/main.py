def take(values, n):
    from itertools import islice

    return list(islice(iter(values), n))


def running(values):
    def sums():
        total = 0
        for x in values:
            total += x
            yield total

    return list(sums())


def shifted(values, offset):
    def add_offset(fn):
        def wrapped(x):
            return fn(x) + offset

        return wrapped

    @add_offset
    def square(x):
        return x * x

    return [square(x) for x in values]


def neighbors(values):
    def pairs():
        it = iter(values)
        for previous in it:
            for current in it:
                yield [previous, current]
                previous = current

    return list(pairs())


if __name__ == "__main__":
    print(take(*[[1, 2, 3], 2]))
