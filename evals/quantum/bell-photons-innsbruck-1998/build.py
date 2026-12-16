"""One case: the bias-voltage scan of the Innsbruck experiment.  Alternate rows of the file are offered as
calibration and scored; the four correlations per row are counted from the sixteen coincidence counts.
"""
import itertools

PAIRS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def largest_chsh(e):
    """Largest of the eight CHSH combinations of four correlations (one sign differs from the other three)."""
    return max(abs(sum(s * x for s, x in zip(signs, e)))
               for signs in itertools.product((1, -1), repeat=4) if signs.count(-1) in (1, 3))


def block(rows):
    out = {"voltage": [row[0] for row in rows]}
    for i, j in PAIRS:
        out[f"e_{i}{j}"] = [row[1][(i, j)][0] for row in rows]
        out[f"s_{i}{j}"] = [row[1][(i, j)][1] for row in rows]
    return out


def build(ctx):
    shared = ctx.pack_module()
    rows = shared.weihs_scan(ctx.data("weihs-1998/scanblue1_R.dat"))
    assert len(rows) == 42
    for _, counted, printed in rows:
        for pair in PAIRS:
            assert abs(counted[pair][0] - printed[pair]) < 0.0011, "layout of the coincidence counts is not the documented one"
    calibration, scored = block(rows[0::2]), block(rows[1::2])
    names = [f"e_{i}{j}" for i, j in PAIRS]
    common = {"particle": "photon-polarization", "state": "psi_minus"}
    s_values, s_errors = [], []
    for k in range(len(scored["voltage"])):
        s_values.append(largest_chsh([scored[name][k] for name in names]))
        s_errors.append(sum(scored["s" + name[1:]][k] ** 2 for name in names) ** 0.5)
    case = {
        "id": "scanblue1",
        "inputs": dict(common, bias_voltage_v=scored["voltage"]),
        "targets": {name: scored[name] for name in names},
        "sigma": {name: scored["s" + name[1:]] for name in names},
        "calibration": {"inputs": dict(common, bias_voltage_v=calibration["voltage"]),
                        "targets": {name: calibration[name] for name in names},
                        "sigma": {name: calibration["s" + name[1:]] for name in names}},
        "meta": {"largest_chsh_s_per_scored_voltage": [round(x, 3) for x in s_values],
                 "its_error": [round(x, 3) for x in s_errors],
                 "scored_voltages_with_s_above_2_by_3_sigma": int(sum(1 for s, e in zip(s_values, s_errors) if s - 2.0 > 3.0 * e)),
                 "coincidences_per_row": [int(sum(row[1][pair][2] for pair in PAIRS)) for row in rows[1::2]]},
    }
    return {"cases": [case]}
