def mean(scores):
    return sum(scores) / len(scores) if scores else None


def median(scores):
    if not scores:
        return None
    ordered = sorted(scores)
    i = len(ordered) // 2
    return (ordered[(len(ordered) - 1) // 2] + ordered[i]) / 2


def ranks(scores):
    result = []
    for score in scores:
        result.append(1 + sum(1 for other in scores if other > score))
    return result


if __name__ == "__main__":
    print(mean(*[[2, 4, 9]]))
