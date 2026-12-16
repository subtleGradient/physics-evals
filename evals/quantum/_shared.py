"""Shared by the evals of the quantum pack: reading the vendored files and counting.

Nothing here knows a theory.  Correlators are counted, errors are binomial.
"""
import csv
import math

import numpy as np

MUNICH_RUNS = {
    # run id: (file under data/munich-bell-2016/, year)
    "2016-04-15": "Bell_2016-04-15_9_pairs.csv",
    "2016-06-14": "Bell_2016-06-14_16_pairs.csv",
}
MUNICH_EVENTS_PER_STATE = 5000      # fixed by the experimenters before each run (Rosenfeld et al. 2017, p.4)
# setting bit -> analyser angle in degrees, in spin space (Rosenfeld et al. 2017, p.2 and Tables S8, S10)
MUNICH_ALICE_DEG = (0.0, 90.0)
MUNICH_BOB_DEG = (-45.0, 45.0)


def correlator(n_same, n_diff):
    """(E, sigma) from counts of equal and unequal outcomes; binomial error, floored at one count."""
    n = n_same + n_diff
    e = (n_same - n_diff) / n
    return e, math.sqrt(max(1.0 - e * e, 1.0 / n) / n)


def munich_counts(ctx, run):
    """{state: 2x2x2x2 array [setting lab 1][setting lab 2][result lab 1][result lab 2]} of the first
    MUNICH_EVENTS_PER_STATE valid events of each heralded state, in file (time) order."""
    path = ctx.data(f"munich-bell-2016/{MUNICH_RUNS[run]}")
    counts = {"Psi+": np.zeros((2, 2, 2, 2), dtype=int), "Psi-": np.zeros((2, 2, 2, 2), dtype=int)}
    taken = {"Psi+": 0, "Psi-": 0}
    with open(path, encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle, delimiter="\t")
        header = next(reader)
        assert header[1:6] == ["Bell-state", "setting lab 1", "result lab 1", "setting lab 2", "result lab 2"], header
        last = None
        for row in reader:
            stamp = int(row[0])
            assert last is None or stamp >= last, "events are not in time order"
            last = stamp
            state = row[1]
            if taken[state] >= MUNICH_EVENTS_PER_STATE:
                continue
            taken[state] += 1
            counts[state][int(row[2]), int(row[4]), int(row[3]), int(row[5])] += 1
    assert taken == {"Psi+": MUNICH_EVENTS_PER_STATE, "Psi-": MUNICH_EVENTS_PER_STATE}, taken
    return counts


def munich_correlators(block):
    """Four correlators and their errors in the order (a,b), (a,b'), (a',b), (a',b'), and the four totals."""
    values, sigmas, totals = [], [], []
    for a in (0, 1):
        for b in (0, 1):
            cell = block[a, b]
            e, s = correlator(int(cell[0, 0] + cell[1, 1]), int(cell[0, 1] + cell[1, 0]))
            values.append(e)
            sigmas.append(s)
            totals.append(int(cell.sum()))
    return values, sigmas, totals


def chsh_rosenfeld(e):
    """Eq. (1) of Rosenfeld et al. 2017: |E(a,b) + E(a,b')| + |E(a',b) - E(a',b')|."""
    return abs(e[0] + e[1]) + abs(e[2] - e[3])


def weihs_matrix(path):
    """The 4x4 coincidence matrix of a '*_R.dat' evaluation file of the Innsbruck experiment.

    Channel order along each axis: (setting 0, +), (setting 1, +), (setting 0, -), (setting 1, -); the
    column index is the first index of the file's E(i,j), the row index the second.  This layout is not
    documented in the deposit; it is the one that reproduces the four E(i,j) printed in the same file,
    and build.py asserts that it does."""
    lines = path.read_text(encoding="latin-1").splitlines()
    start = next(k for k, line in enumerate(lines) if line.startswith("Matrix"))
    matrix = np.array([[int(x) for x in lines[start + 2 + r].split()] for r in range(4)])
    printed = {}
    for line in lines:
        if line.startswith("E("):
            key, value, error = line.replace(":", " ").split()[:3]
            printed[key] = (float(value), float(error))
        if line.startswith("S:"):
            printed["S"] = tuple(float(x) for x in line.split()[1:3])
        if line.startswith("Coincidences:"):
            printed["coincidences"] = int(line.split()[1])
    return matrix, printed


def weihs_correlators(matrix):
    """{(i, j): (E, sigma, N)} from a 4x4 matrix in the layout of weihs_matrix()."""
    out = {}
    for i in (0, 1):            # column setting: first index
        for j in (0, 1):        # row setting: second index
            sub = matrix[np.ix_([j, j + 2], [i, i + 2])]
            e, s = correlator(int(sub[0, 0] + sub[1, 1]), int(sub[0, 1] + sub[1, 0]))
            out[(i, j)] = (e, s, int(sub.sum()))
    return out


def weihs_scan(path):
    """Rows of a bias-scan evaluation file ('scan*_R.dat'): list of (voltage, {(i, j): (E, sigma, N)}, printed E's).

    Columns: bias voltage, a second voltage (0 throughout), four singles and their sum for each side,
    sixteen coincidence counts and their sum, then the experimenters' four correlations with errors, S
    with error and its excess over 2 in standard deviations.  The sixteen counts are the 4x4 matrix of
    weihs_matrix(), row by row; the layout is checked against the printed correlations by build.py."""
    rows = []
    for line in path.read_text(encoding="latin-1").splitlines()[4:]:
        fields = line.split()
        if len(fields) < 39:
            continue
        numbers = [float(x) for x in fields]
        matrix = np.array(numbers[12:28], dtype=int).reshape(4, 4)
        assert matrix.sum() == int(numbers[28])
        printed = {(0, 0): numbers[29], (0, 1): numbers[31], (1, 0): numbers[33], (1, 1): numbers[35]}
        rows.append((numbers[0], weihs_correlators(matrix), printed))
    return rows
