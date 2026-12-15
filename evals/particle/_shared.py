"""Readers shared by the particle-physics evals.

Everything here turns a vendored file into plain numbers.  No physics model is
applied except where a docstring says so.
"""
import math
import sqlite3

import numpy as np

# ---------------------------------------------------------------------------
# PDG compilation of R = sigma(e+ e- -> hadrons) / sigma_point(mu+ mu-)
# ---------------------------------------------------------------------------

R_FILE = "pdg-hadronic-2022/rpp2022-hadronicrpp_page1001.dat"

# The file's 'sys(ptp,%)' column is a percentage for every publication except
# this one, where it holds the absolute systematic uncertainty of R.  Internal
# evidence: a 0.04% systematic error on a hadronic cross section is not
# credible, 0.04 absolute (1.8% of R = 2.2) is the systematic error KEDR quote.
R_PTP_IS_ABSOLUTE = {"ANASHIN 18A"}


def _number(text):
    text = text.strip()
    return float(text) if text else 0.0


def read_r_points(path):
    """Every point of the compilation.

    The columns follow the Fortran format printed at the end of the file:
    f10.5,2x,f10.5,1x,f10.5,2x,f10.5,2x,f10.5,1x,f10.5,2x,f10.5,3x,a15,3x,a15,3x,f6.2,1x,f6.2,2x,a132.
    A line whose energy field is blank adds one more point-to-point systematic
    source to the preceding point.
    """
    points = []
    for raw in path.read_text().splitlines():
        if raw.startswith("*") or not raw.strip():
            continue
        line = raw.ljust(270)
        energy = _number(line[0:10])
        source = (_number(line[119:125]), _number(line[126:132]), line[134:].strip().strip("'").strip())
        if energy > 0:
            points.append({
                "sqrt_s_gev": energy, "bin_lo": _number(line[12:22]), "bin_hi": _number(line[23:33]),
                "r": _number(line[35:45]), "stat_up": _number(line[47:57]), "stat_down": _number(line[58:68]),
                "norm_percent": _number(line[70:80]), "code": line[83:98].strip(), "reference": line[101:116].strip(),
                "ptp": [source],
            })
        else:
            points[-1]["ptp"].append(source)
    return points


def r_block(points, ptp_model="norm-if-alone"):
    """Targets and covariance of a set of R points.

    stat            uncorrelated; the mean of the up and down errors
    norm.(%)        fully correlated among the points of one publication
    sys(ptp)        all sources of a point added in quadrature, then
                    'norm-if-alone' (default): fully correlated within a publication that quotes no
                        separate normalization error (the file's header says that a normalization
                        uncertainty that varies from point to point was put in this column), and
                        uncorrelated where a normalization error is quoted separately;
                    'uncorrelated': always uncorrelated (the literal reading of the column name).
    Correlations between publications are not modelled.
    """
    points = sorted(points, key=lambda point: (point["sqrt_s_gev"], point["code"]))
    energy = np.array([point["sqrt_s_gev"] for point in points])
    value = np.array([point["r"] for point in points])
    stat = np.array([0.5 * (abs(point["stat_up"]) + abs(point["stat_down"])) for point in points])
    norm = np.array([point["norm_percent"] / 100.0 * point["r"] for point in points])
    ptp = []
    for point in points:
        size = math.sqrt(sum((0.5 * (abs(up) + abs(down))) ** 2 for up, down, _ in point["ptp"]))
        ptp.append(size if point["code"] in R_PTP_IS_ABSOLUTE else size / 100.0 * point["r"])
    ptp = np.array(ptp)
    codes = [point["code"] for point in points]
    cov = np.diag(stat ** 2)
    for code in sorted(set(codes)):
        index = np.array([i for i, name in enumerate(codes) if name == code])
        cov[np.ix_(index, index)] += np.outer(norm[index], norm[index])
        alone = not np.any(norm[index] > 0)
        if ptp_model == "norm-if-alone" and alone:
            cov[np.ix_(index, index)] += np.outer(ptp[index], ptp[index])
        else:
            cov[index, index] += ptp[index] ** 2
    return {"sqrt_s_gev": energy, "r": value, "cov": cov, "codes": codes,
            "stat": stat, "norm": norm, "ptp": ptp}


# ---------------------------------------------------------------------------
# HEPData tables of alpha_s at a scale
# ---------------------------------------------------------------------------

def read_hepdata_table(path):
    """One independent variable, one dependent variable -> (x, value, [{label: (plus, minus)}]).

    x is the quoted value, or the middle of the quoted bin.  Errors are kept
    by label, with their signs removed.
    """
    import yaml
    table = yaml.safe_load(path.read_text())
    xs = []
    for entry in table["independent_variables"][0]["values"]:
        xs.append(float(entry["value"]) if "value" in entry else 0.5 * (float(entry["low"]) + float(entry["high"])))
    values, errors = [], []
    for entry in table["dependent_variables"][0]["values"]:
        values.append(float(entry["value"]))
        by_label = {}
        for index, error in enumerate(entry.get("errors", [])):
            label = error.get("label", "")
            if label in by_label:                      # ALEPH 1991 has two errors labelled 'sys'
                label = f"{label}#{index}"
            if "symerror" in error:
                by_label[label] = (abs(float(error["symerror"])), abs(float(error["symerror"])))
            else:
                by_label[label] = (abs(float(error["asymerror"]["plus"])), abs(float(error["asymerror"]["minus"])))
        errors.append(by_label)
    return np.array(xs), np.array(values), errors


def alpha_s_block(values, errors, correlated_labels):
    """Covariance of one analysis: errors whose label contains one of
    correlated_labels are fully correlated between its points, the rest are
    uncorrelated.  An asymmetric error enters as the mean of its two sides."""
    n = len(values)
    cov = np.zeros((n, n))
    for label in sorted({label for row in errors for label in row}):
        size = np.array([0.5 * sum(row.get(label, (0.0, 0.0))) for row in errors])
        if any(key in label for key in correlated_labels):
            cov += np.outer(size, size)
        else:
            cov += np.diag(size ** 2)
    return cov
