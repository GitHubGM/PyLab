import csv
import io
import json


def read_lines(filename):
    try:
        with open(filename, encoding="utf8") as stream:
            return stream.read().splitlines()
    except FileNotFoundError:
        return []


def integers(text):
    values = []
    for line in text.splitlines():
        try:
            values.append(int(line))
        except ValueError:
            continue
    return values


def names(text):
    return [row["name"] for row in csv.DictReader(io.StringIO(text)) if row.get("name")]


def object_or_empty(text):
    try:
        value = json.loads(text)
    except ValueError:
        return {}
    return value if isinstance(value, dict) else {}


if __name__ == "__main__":
    print(read_lines("morning.txt"))
