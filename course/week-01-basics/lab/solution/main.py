def kilometres(metres):
    return metres / 1000


def fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def duration_label(seconds):
    return f"{seconds / 60:.2f} min"


if __name__ == "__main__":
    print(kilometres(*[1250]))
