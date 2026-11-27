def clean(rows):
    """Return [trimmed site, float value] rows for all usable observations in encounter order. Treat a blank or non-string site as invalid. Inputs contain no booleans."""
    return None


def summary(rows):
    """Return a mapping from site to an object with count and mean fields for its clean observations. Report the numeric mean without rounding."""
    return None


def chart(rows):
    """Use Matplotlib Agg to create one bar per clean site, ordered by site name, with height equal to its mean. Return an object containing labels and heights lists extracted from the plotted axes. Close the figure."""
    return None


if __name__ == "__main__":
    print(clean(*[[[" A ", "2"], ["B", "bad"]]]))
