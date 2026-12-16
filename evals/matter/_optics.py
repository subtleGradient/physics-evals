"""Shared by the optical evals of the matter pack: the refractiveindex.info tables and the error rules.

The tables are YAML files copied unchanged from the refractiveindex.info database (CC0) into
data/refractiveindex-info/.  Only entries of type "tabulated n" are read as measurements; a "formula"
entry is somebody's fit and is used for nothing but an estimate of how far two laboratories differ.

Error rules, fixed before any theory was run (no file here prints an uncertainty):

  last digit   a printed value is taken to be good to one unit of its last printed digit
               (the smallest power of ten of which every value of the table is a multiple);
  scatter      the root-mean-square residual of a table about a smooth curve through itself
               (a cubic in 1/lambda^2 fitted to 1/(n-1), corrected for the four fitted numbers);
  point error  the larger of the two;
  common error a fractional error on n-1 shared by every point of a case, taken from the one place
               where two laboratories' tables of the same gas overlap (krypton: Smith et al. 1976
               against Koch 1949), or from the comparison the eval names.
"""
import math

import numpy as np
import yaml

ROOT = "refractiveindex-info"


def read(ctx, relative):
    """The parsed YAML of one database file."""
    return yaml.safe_load(ctx.data(f"{ROOT}/{relative}").read_text(encoding="utf-8"))


def table(ctx, relative):
    """(wavelength_um, n) arrays of the 'tabulated n' block of one file, in file order."""
    for block in read(ctx, relative)["DATA"]:
        if block["type"] == "tabulated n":
            rows = [[float(x) for x in line.split()] for line in block["data"].strip().splitlines()]
            array = np.array(rows)
            return array[:, 0], array[:, 1]
    raise ValueError(f"{relative}: no tabulated n")


def formula6(ctx, relative):
    """n-1 as a function of wavelength_um for a file whose data block is 'formula 6' (a fit; not a target)."""
    block = read(ctx, relative)["DATA"][0]
    if block["type"] != "formula 6":
        raise ValueError(f"{relative}: not formula 6")
    c = [float(x) for x in block["coefficients"].split()]

    def refractivity(wavelength_um):
        inverse = 1.0 / np.asarray(wavelength_um, dtype=float) ** 2
        return c[0] + sum(c[i] / (c[i + 1] - inverse) for i in range(1, len(c) - 1, 2))
    return refractivity


def last_digit(values):
    """Smallest power of ten of which every printed value is a multiple.  The values are floats read from
    printed decimals, so the shortest decimal that reproduces each float is the printed one less its
    trailing zeros; a table in which every value ends in zero is thereby read one digit shorter."""
    decimals = 0
    for value in np.asarray(values, dtype=float).ravel():
        text = repr(float(value))
        if "e" in text or "." not in text:
            raise ValueError(f"cannot read the printed digits of {text}")
        decimals = max(decimals, len(text.split(".")[1].rstrip("0")))
    return 10.0 ** -decimals


def scatter(wavelength_um, n):
    """RMS residual of n-1 about a cubic in 1/lambda^2 fitted to 1/(n-1), with the four fitted numbers removed."""
    x = 1.0 / np.asarray(wavelength_um, dtype=float) ** 2
    y = np.asarray(n, dtype=float) - 1.0
    centre, width = x.mean(), x.std()
    coefficients = np.polyfit((x - centre) / width, 1.0 / y, 3)
    residual = y - 1.0 / np.polyval(coefficients, (x - centre) / width)
    return math.sqrt(float(np.sum(residual ** 2)) / (len(x) - 4))


def point_error(wavelength_um, n):
    return max(last_digit(n), scatter(wavelength_um, n))


def interpolate(wavelength_um, n, at_um):
    """n-1 at other wavelengths inside a table: the parabola in 1/lambda^2 through the three nearest points.
    Used only to compare two tables where they overlap (data against data)."""
    x = 1.0 / np.asarray(wavelength_um, dtype=float) ** 2
    y = np.asarray(n, dtype=float) - 1.0
    out = []
    for wavelength in np.atleast_1d(at_um):
        xx = 1.0 / wavelength ** 2
        nearest = np.argsort(np.abs(x - xx))[:3]
        out.append(float(np.polyval(np.polyfit(x[nearest], y[nearest], 2), xx)))
    return np.array(out)


def krypton_interlab(ctx):
    """Smith et al. (1976) over Koch (1949) for krypton where the tables overlap: (mean ratio, sd, points)."""
    smith_w, smith_n = table(ctx, "Kr/nk/Smith.yml")
    koch_w, koch_n = table(ctx, "Kr/nk/Koch.yml")
    inside = smith_w >= koch_w.min()
    ratio = (smith_n[inside] - 1.0) / interpolate(koch_w, koch_n, smith_w[inside])
    return float(ratio.mean()), float(ratio.std(ddof=1)), int(inside.sum())


def densities(ctx):
    """{(fluid, state, temperature_k): number density per m3} from data/coolprop-noble-fluids/densities.csv."""
    out = {}
    for line in ctx.data("coolprop-noble-fluids/densities.csv").read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or line.startswith("fluid"):
            continue
        fluid, state, temperature, _pressure, _molar, number, _eos = line.split(",")
        out[(fluid, state, float(temperature))] = float(number)
    return out
