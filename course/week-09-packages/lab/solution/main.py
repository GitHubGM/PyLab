def report_rows(stock):
    return [[key, stock[key]] for key in sorted(stock)]


def row_text(product, quantity):
    return f"{product} | {quantity}"


def render_report(stock):
    from io import StringIO
    from rich.console import Console

    stream = StringIO()
    console = Console(
        file=stream, width=80, color_system=None, highlight=False, emoji=False
    )
    console.print("STOCK")
    for name, qty in report_rows(stock):
        console.print(row_text(name, qty), markup=False)
    return stream.getvalue()


if __name__ == "__main__":
    print(report_rows(*[{"b": 2, "a": 0}]))
