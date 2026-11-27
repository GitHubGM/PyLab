import csv
import io
import json


def read_lines(filename):
    """Read a UTF-8 workspace file. Return its lines, or an empty list if it is absent."""
    return None


def integers(text):
    """Parse one integer per nonblank line. Ignore lines that int cannot convert. Preserve valid values in order, including negative values and zero."""
    return None


def names(text):
    """Read a CSV table with a name column and return its nonempty name fields in encounter order. Quoted commas are valid inside a name."""
    return None


def object_or_empty(text):
    """Decode JSON and return its top-level object. Return an empty dictionary for malformed JSON or any other top-level type."""
    return None


if __name__ == "__main__":
    print(read_lines("morning.txt"))
