def subtotal(price, quantity):
    return price * quantity


def elapsed(hours, minutes):
    return hours * 60 + minutes


def share(total, people):
    return total / people


def reading(sensor, value):
    return f"{sensor} = {value:.2f}"


if __name__ == "__main__":
    print(subtotal(*[3, 4]))
