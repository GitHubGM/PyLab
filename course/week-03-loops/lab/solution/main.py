def rounds(secret, guesses):
    count = 0
    for digit in guesses:
        count += 1
        if int(digit) == secret:
            break
    return count


def closest(secret, guesses):
    best = -1
    for digit in guesses:
        gap = abs(int(digit) - secret)
        if best == -1 or gap < best:
            best = gap
    return best


def game_score(secret, guesses):
    k = 0
    for digit in guesses:
        k += 1
        if int(digit) == secret:
            return max(0, 11 - k)
    return 0


if __name__ == "__main__":
    print(rounds(*[4, "1249"]))
