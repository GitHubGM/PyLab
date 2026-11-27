def report_rows(stock):
    """Return a sorted list of [product, quantity] pairs, ordered by product name. Preserve zero quantities."""
    return None


def row_text(product, quantity):
    """Return the literal product name, a space, a vertical bar, another space and the integer quantity."""
    return None


def render_report(stock):
    """Return a Rich-rendered string beginning with STOCK and a newline, then one formatted row and newline per product. Disable color, markup, emoji and highlighting. Width is 80."""
    return None


if __name__ == "__main__":
    print(report_rows(*[{"b": 2, "a": 0}]))
