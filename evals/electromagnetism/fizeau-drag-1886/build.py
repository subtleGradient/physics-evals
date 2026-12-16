"""One case: the three series of Michelson and Morley's 1886 repetition of Fizeau's moving-water experiment.

Asked: the displacement of the fringes, in fringes, when the flow is reversed, for each series.
The paper prints each series reduced to a 10 m tube and 1 m/s; the target undoes that reduction with
the length and speed of the series (the reduction is linear in both).

Error model (fixed before any theory was run, see README): a common fractional error of 0.02/0.434
(the paper's "possible error" of the drag coefficient over its value) on all three series, plus an
independent 1.6 percent per series (the scatter of the three reduced values about their mean).

The refractive index is the square root of the paper's n^2.  The dispersion of water, which the
paper does not mention and which relativity needs, is computed here from the Sellmeier fit of
Daimon and Masumura (2007, 20.0 C) at the paper's wavelength.
"""
import math
import statistics

import yaml

POSSIBLE_ERROR_KEYS = ("possible_error", "drag_coefficient")


def sellmeier(coefficients, wavelength_um):
    """refractiveindex.info 'formula 2': n^2 - 1 = c0 + sum_i B_i w^2 / (w^2 - C_i), C_i in um^2."""
    total = coefficients[0]
    for b, c in zip(coefficients[1::2], coefficients[2::2]):
        total += b * wavelength_um ** 2 / (wavelength_um ** 2 - c)
    return math.sqrt(1.0 + total)


def water_dispersion(ctx, wavelength_um):
    record = yaml.safe_load(ctx.data("tabletop-originals/water_daimon2007_20C.yml").read_text(encoding="utf-8"))
    coefficients = [float(x) for x in record["DATA"][0]["coefficients"].split()]
    step = 1.0e-4
    slope = (sellmeier(coefficients, wavelength_um + step) - sellmeier(coefficients, wavelength_um - step)) / (2 * step)
    return sellmeier(coefficients, wavelength_um), slope


def build(ctx):
    data = yaml.safe_load(ctx.data("tabletop-originals/michelson_morley1886.yaml").read_text(encoding="utf-8"))
    adopted, series, final = data["adopted"], data["series"], data["final"]
    wavelength_m = adopted["wavelength_cm"] / 100.0
    modern_index, dn_dlambda_per_um = water_dispersion(ctx, wavelength_m * 1.0e6)
    lengths = [row["length_m"] for row in series]
    speeds = [row["axis_speed_m_s"] for row in series]
    reduced = [row["reduced_displacement"] for row in series]
    targets = [r * (l / 10.0) * s for r, l, s in zip(reduced, lengths, speeds)]
    scatter = statistics.stdev(reduced) / statistics.mean(reduced)
    common = final["possible_error"] / final["drag_coefficient"]
    case = {
        "id": "water-three-series",
        "inputs": {
            "medium": "water",
            "column_length_m": lengths,
            "medium_speed_m_s": speeds,
            "refractive_index": round(math.sqrt(adopted["index_squared"]), 5),
            "dispersion_dn_dlambda_per_um": round(dn_dlambda_per_um, 5),
            "wavelength_m": wavelength_m,
        },
        "targets": {"fringe_displacement_on_reversal": targets},
        "sigma": {"fringe_displacement_on_reversal": [scatter * t for t in targets]},
        "corr_frac": {"fringe_displacement_on_reversal": common},
        "meta": {"reduced_displacements_printed": reduced, "independent_fraction": scatter, "common_fraction": common,
                 "drag_coefficient_printed": final["drag_coefficient"],
                 "drag_coefficient_from_printed_constants": final["reduced_displacement"] * wavelength_m * adopted["light_speed_cm_s"] / 100.0
                 / (4 * 10.0 * adopted["index_squared"] * 1.0),
                 "index_from_sellmeier_20C": modern_index},
    }
    probe = {"inputs": dict(case["inputs"], column_length_m=[1.5, 10.0], medium_speed_m_s=[3.0, 1.0]),
             "n": {"fringe_displacement_on_reversal": 2}}          # two tubes asked: two numbers expected back
    return {"cases": [case], "probe_inputs": [probe]}
