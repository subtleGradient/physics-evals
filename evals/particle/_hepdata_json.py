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
    """[(label, size)] of one cell.  An asymmetric error enters as the mean of its two sides, without
    moving the central value (the convention of particle/alpha-s-running)."""
    found = []
    for error in cell.get("errors", []):
        if error.get("hide"):
            continue
        if "symerror" in error:
            size = abs(float(error["symerror"]))
        else:
            size = 0.5 * (abs(float(error["asymerror"]["plus"])) + abs(float(error["asymerror"]["minus"])))
        found.append((error.get("label", ""), size))
    return found


def covariance(cells, correlated=()):
    """Covariance of the cells of one analysis: an error whose label contains one of 'correlated' is fully
    correlated between the cells, every other error is uncorrelated."""
    import numpy as np
    labels = sorted({label for cell in cells for label, _ in errors_of(cell)})
    cov = np.zeros((len(cells), len(cells)))
    for label in labels:
        size = np.array([dict(errors_of(cell)).get(label, 0.0) for cell in cells])
        if any(key in label for key in correlated):
            cov += np.outer(size, size)
        else:
            cov += np.diag(size ** 2)
    return cov


def quadrature(cell):
    return math.sqrt(sum(size ** 2 for _, size in errors_of(cell)))


def rows(table):
    """[(x value as printed, [cells])] in file order."""
    return [(row["x"][0].get("value"), row["y"]) for row in table["values"]]
