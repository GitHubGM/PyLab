class Account:
    def __init__(self, start):
        self.balance = start
        self.history = []

    def apply(self, operation, amount):
        if amount <= 0 or (operation == "withdraw" and amount > self.balance):
            return False
        self.balance += amount if operation == "deposit" else -amount
        self.history.append(self.balance)
        return True


def replay(start, actions):
    account = Account(start)
    return account, [account.apply(op, n) for op, n in actions]


def closing(start, actions):
    return replay(start, actions)[0].balance


def decisions(start, actions):
    return replay(start, actions)[1]


def balances(start, actions):
    return replay(start, actions)[0].history


if __name__ == "__main__":
    print(closing(*[10, [["deposit", 5], ["withdraw", 4]]]))
