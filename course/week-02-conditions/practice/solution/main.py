def freezing(celsius):
    return celsius <= 0


def admit(age, accompanied):
    return age >= 16 or accompanied


def sign_label(number):
    if number < 0:
        return "negative"
    if number == 0:
        return "zero"
    return "positive"


def booking(age, weekend):
    if age < 12:
        return 3
    return 9 if weekend else 7


if __name__ == "__main__":
    print(freezing(*[4]))
