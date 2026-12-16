"""The fraction of three-jet events in e+ e- annihilation against energy, at one jet resolution.

One case.  The theory is handed the fraction measured at 34.6 GeV (JADE's most precise energy) and is
asked for the fraction at four other PETRA energies and at the Z resonance (OPAL 1991, L3 1990), for the
same jet definition.  No coupling constant is an input.

Error model (fixed before any theory was run, see README): the published error of each point,
uncorrelated, plus the error of the reference point, which moves every answer of a theory that scales
with the reference by the same fraction and is therefore entered as a fully correlated fractional error.
"""
import numpy as np

YCUT = 0.08                 # our choice among the eight columns of the JADE table, see README
REFERENCE_GEV = 34.6
OFF_GRID = [14.0, 58.0, 133.0, 189.0, 500.0]      # energies with no entry in the vendored tables


def _row(hep, table, x_text):
    for x, cells in hep.rows(table):
        if x is not None and abs(float(x) - float(x_text)) < 1e-9:
            return cells
    raise ValueError(f"no row {x_text}")


def build(ctx):
    hep = ctx.pack_module("_hepdata_json")

    jade = hep.load(ctx.data("hepdata-qcd-jets/ins263579_jade_1988_Table-2.json"))
    ycuts = [float(entry["value"]) for entry in jade["qualifiers"]["YCUT"]]
    column = ycuts.index(YCUT)
    points, reference = [], None
    for energy, cells in hep.rows(jade):
        value, error = float(cells[column]["value"]), hep.quadrature(cells[column])
        if abs(float(energy) - REFERENCE_GEV) < 1e-9:
            reference = (value, error)
        else:
            points.append((float(energy), value, error, f"JADE 1988, Table 2, sqrt(s) = {energy} GeV, y_cut = {YCUT}"))

    # column 1 of both LEP tables is the three-jet fraction in percent
    opal = hep.load(ctx.data("hepdata-qcd-jets/ins299833_opal_1991_Table-1.json"))
    cell = _row(hep, opal, YCUT)[1]
    points.append((91.2, float(cell["value"]), hep.quadrature(cell),
                   "OPAL 1991, Table 1 (E0 scheme), energies 88.3 to 95.0 GeV around the Z, entered as 91.2"))
    l3 = hep.load(ctx.data("hepdata-qcd-jets/ins298078_l3_1990_Table-1.json"))
    cell = _row(hep, l3, YCUT)[1]
    points.append((91.22, float(cell["value"]), hep.quadrature(cell), "L3 1990, Table 1, sqrt(s) = 91.22 GeV"))

    # shown in the report, not scored: OPAL's first data (a subset of the events in OPAL 1991), printed as fractions
    first = hep.load(ctx.data("hepdata-qcd-jets/ins283783_opal_1990_Table-1.json"))
    cell = _row(hep, first, YCUT)[1]
    opal_1990 = (100.0 * float(cell["value"]), 100.0 * hep.quadrature(cell))

    targets = np.array([value for _, value, _, _ in points])
    own = np.array([error for _, _, error, _ in points])
    common = reference[1] / reference[0]
    cov = np.diag(own ** 2) + common ** 2 * np.outer(targets, targets)
    case = {
        "id": "petra-to-lep",
        "inputs": {
            "sqrt_s_gev": [energy for energy, _, _, _ in points],
            "ycut": YCUT,
            "reference_sqrt_s_gev": REFERENCE_GEV,
            "reference_three_jet_percent": reference[0],
        },
        "targets": {"three_jet_percent": targets.tolist()},
        "cov": {"three_jet_percent": cov.tolist()},
        "meta": {"sources": [source for _, _, _, source in points],
                 "published_errors_percent": own.tolist(),
                 "reference": f"JADE 1988, Table 2, 34.6 GeV: {reference[0]} +- {reference[1]} percent",
                 "common_fractional_error_from_reference": common,
                 "opal_1990_not_scored_percent": list(opal_1990)},
    }
    probe = {"inputs": dict(case["inputs"], sqrt_s_gev=OFF_GRID), "n": {"three_jet_percent": len(OFF_GRID)}}
    return {"cases": [case], "probe_inputs": [probe]}
