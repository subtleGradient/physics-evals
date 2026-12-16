"""Shared by the evals of the matter pack: the NIST WebBook tables of water and the error model.

The tables print five significant figures.  The error model of the pack is built from that and from
nothing else:

  rounding     a printed number is the true table value rounded to its last printed digit, so it is
               off by a uniform error of standard deviation (one unit of the last digit) / sqrt(12);
  differencing a derivative is taken with the five-point, fourth-order central stencil; its rounding
               error follows from the stencil weights, and its truncation error is bounded by the
               difference between the five-point and the three-point (second-order) results.

Nothing is smoothed and nothing is fitted.
"""
import csv
import math

FILES = {"saturation": "nist-webbook-water/saturation_273-647K.tsv",
         "isobar": "nist-webbook-water/isobar_0.1MPa_274-600K.tsv"}

# Five-point central first derivative on a uniform grid: sum(w_k f(x + k h)) / h, k = -2..2.
STENCIL = (1.0 / 12.0, -8.0 / 12.0, 0.0, 8.0 / 12.0, -1.0 / 12.0)
STENCIL_NORM = math.sqrt(sum(weight * weight for weight in STENCIL))


def last_digit(text):
    """One unit of the last printed digit of a number as the table prints it ('205.99' -> 0.01)."""
    mantissa, _, exponent = text.lower().partition("e")
    decimals = len(mantissa.partition(".")[2])
    return 10.0 ** ((int(exponent) if exponent else 0) - decimals)


def rounding_sigma(text):
    return last_digit(text) / math.sqrt(12.0)


def read(ctx, which):
    """Rows of a table as {column: (value, rounding sigma)}; the 'Phase' column stays text."""
    rows = []
    with open(ctx.data(FILES[which]), newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle, delimiter="\t"):
            row = {}
            for column, text in record.items():
                text = text.strip()
                try:
                    row[column] = (float(text), rounding_sigma(text))
                except ValueError:
                    row[column] = text
            rows.append(row)
    return rows


def derivative(values, sigmas, step):
    """Five-point derivative at the middle of five equally spaced values.

    Returns (derivative, rounding sigma, truncation bound).  The rounding sigma propagates the
    five independent rounding errors through the stencil.  The truncation bound is the distance to
    the three-point result, which is the leading error of the three-point formula and therefore an
    overestimate of the error of the five-point one wherever the function is smooth on the stencil.
    """
    assert len(values) == 5 and len(sigmas) == 5
    five = sum(weight * value for weight, value in zip(STENCIL, values)) / step
    three = (values[3] - values[1]) / (2.0 * step)
    rounding = math.sqrt(sum((weight * sigma) ** 2 for weight, sigma in zip(STENCIL, sigmas))) / step
    return five, rounding, abs(five - three)


def quadrature(*terms):
    return math.sqrt(sum(term * term for term in terms))
