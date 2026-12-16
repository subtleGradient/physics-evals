"""Reader for HEPData tables saved in the site's JSON layout (the owner's 03_hepdata upload).

A table is {"headers": [...], "qualifiers": {...}, "values": [{"x": [...], "y": [{"value", "errors", "group"}]}]}.
Nothing here applies a physics model.
"""
import json
import math


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def number(text):
    """A printed value as a float; None for the '-' that marks an empty cell."""
    try:
        return float(text)
    except (TypeError, ValueError):
        return None


def errors_of(cell):
    """[(label, size)] of one cell; symmetric errors only (none of the tables used here has another kind)."""
    found = []
    for error in cell.get("errors", []):
        if error.get("hide"):
            continue
        found.append((error.get("label", ""), abs(float(error["symerror"]))))
    return found


def quadrature(cell):
    return math.sqrt(sum(size ** 2 for _, size in errors_of(cell)))


def rows(table):
    """[(x value as printed, [cells])] in file order."""
    return [(row["x"][0].get("value"), row["y"]) for row in table["values"]]
