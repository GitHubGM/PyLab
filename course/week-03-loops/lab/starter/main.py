def rounds(secret, guesses):
    """Return the number of guesses consumed, counting the first matching guess. Consume the entire string if the secret is absent."""
    return None


def closest(secret, guesses):
    """Return the smallest absolute difference between any guess and the secret. Return -1 when no guess was made."""
    return None


def game_score(secret, guesses):
    """A win on turn k earns the larger of zero and 11 minus k. Return zero if the game ends without a correct guess."""
    return None


if __name__ == "__main__":
    print(rounds(*[4, "1249"]))
