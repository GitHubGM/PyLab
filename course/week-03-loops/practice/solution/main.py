def sum_to(n):
    total = 0
    for value in range(1, n + 1):
        total += value
    return total


def even_count(n):
    count = 0
    for k in range(1, n + 1):
        if k % 2 == 0:
            count += 1
    return count


def reward(n):
    value = 1
    for k in range(1, n + 1):
        value *= k
    return value


def days(target, daily):
    points = count = 0
    while points < target:
        points += daily
        count += 1
    return count


if __name__ == "__main__":
    print(sum_to(*[4]))
