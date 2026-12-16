"""One case per experiment or run: the CHSH combination of four measured correlations.

Inputs are what the experimenters set or measured beforehand: the four analyser directions and the correlation
of the source along two fixed axes.  The target is the printed S.  See README.md for how each input was read.
"""
import math

SQRT8 = 2.0 * math.sqrt(2.0)

# Questions with no measured answer: analyser directions (a0, a1, b0, b1) in degrees, correlations along Z and X,
# readout fidelities.  They include arrangements at which no local model and no quantum state reaches 2.
OFF_GRID = [
    ((0.0, 90.0), (45.0, 135.0), -1.0, -1.0, 1.0, 1.0),
    ((0.0, 60.0), (30.0, 90.0), -1.0, -1.0, 1.0, 1.0),
    ((0.0, 20.0), (10.0, 30.0), -1.0, -1.0, 1.0, 1.0),
    ((0.0, 0.0), (0.0, 0.0), -1.0, -1.0, 1.0, 1.0),
    ((0.0, 90.0), (45.0, -45.0), 1.0, 1.0, 1.0, 1.0),
    ((90.0, 0.0), (45.0, 135.0), -0.8, -0.6, 0.95, 0.9),
    ((0.0, 90.0), (0.0, 90.0), -1.0, 0.0, 1.0, 1.0),
    ((10.0, 130.0), (70.0, 250.0), -0.9, -0.9, 1.0, 1.0),
]


def _inputs(a, b, zz, xx, fa=1.0, fb=1.0):
    return {"setting_a_deg": [float(a[0]), float(a[1])], "setting_b_deg": [float(b[0]), float(b[1])],
            "correlation_zz": zz, "correlation_xx": xx, "readout_fidelity_a": fa, "readout_fidelity_b": fb}


def build(ctx):
    shared = ctx.pack_module("_foundations")
    doc = shared.load(ctx, "bell_tests")
    cases = []

    # Weihs et al. 1998.  Polarizer angles; on the Poincare sphere the angle is doubled.  The minus sign of the
    # combination goes on (Alice 0 deg, Bob 67.5 deg): the placement for which the paper's own 2 sqrt 2 holds.
    w = shared.numbers(doc, "weihs1998")
    visibility = w["visibility"]
    sigma_visibility = 0.005          # "about 97%": half a unit of the last printed digit (our choice, see README)
    cases.append({
        "id": "weihs-1998-innsbruck",
        "inputs": _inputs((2 * w["alice_polarizer_deg"][1], 2 * w["alice_polarizer_deg"][0]),
                          (2 * w["bob_polarizer_deg"][0], 2 * w["bob_polarizer_deg"][1]), -visibility, -visibility),
        "targets": {"chsh_s": w["chsh_s"]},
        "sigma": {"chsh_s": shared.quadrature(w["chsh_s_sigma"], SQRT8 * sigma_visibility)},
        "meta": {"printed": "S = 2.73 +- 0.02, a typical run of 14700 coincidences in 10 s", "statistical_sigma": w["chsh_s_sigma"],
                 "characterisation_sigma": SQRT8 * sigma_visibility, "loopholes_open": "detection (5 % collection efficiency)"},
    })

    # Hensen et al. 2015 and the second run of 2016.  Rotation angles of the spin readout from Z.  The source is
    # described by the authors' fidelity F to the singlet; read as pure dephasing (ZZ kept, XX reduced to 2F - 1).
    h = shared.numbers(doc, "hensen2015")
    eps = h["angle_epsilon_over_pi"]
    b_angle = 180.0 * (h["angle_b_base_over_pi"] + eps)
    hensen_inputs = _inputs((180.0 * h["angle_a0_over_pi"], 180.0 * h["angle_a1_over_pi"]), (-b_angle, b_angle),
                            -1.0, -(2.0 * h["state_fidelity"] - 1.0), h["readout_fidelity_a"], h["readout_fidelity_b"])
    h2 = shared.numbers(doc, "hensen2016")
    # One case for both runs (245 and 300 trials): the two have the same inputs, and the second paper prints the
    # weighted combination.  The single-run values are kept in meta.
    cases.append({
        "id": "hensen-delft-2015-2016",
        "inputs": hensen_inputs,
        "targets": {"chsh_s": h2["combined_s"]},
        "sigma": {"chsh_s": shared.quadrature(h2["combined_s_sigma"], h["expected_s_sigma"])},
        "meta": {"printed": "S_combined = 2.38 +- 0.136 (first run 2.42 +- 0.20 with 245 trials, second 2.35 +- 0.18 with 300 trials, psi- and psi+ events)",
                 "statistical_sigma": h2["combined_s_sigma"], "characterisation_sigma": h["expected_s_sigma"],
                 "run1_s": h["chsh_s"], "run2_s": h2["chsh_s"], "authors_expected_s": h["expected_s"], "loopholes_open": "none claimed"},
    })

    # Rosenfeld et al. 2017.  No characterisation of the atom-atom state is printed, so the contrast given to a
    # theory is the one the same apparatus showed in its preceding run: S_previous / (2 sqrt 2).
    r = shared.numbers(doc, "rosenfeld2017")
    a0, a1 = r["angles_alice_deg"]
    b_minus, b_plus = r["angles_bob_deg"]
    runs = ["2015_11_27", "2016_04_07", "2016_04_15", "2016_06_14"]
    for previous, run in zip(runs[:-1], runs[1:]):
        contrast = r[f"s_{previous}"] / SQRT8
        cases.append({
            "id": f"rosenfeld-munich-{run.replace('_', '-')}",
            # minus sign on (alpha' = 90 deg, beta = -45 deg): the paper's Eq. (1) for the singlet-like state
            "inputs": _inputs((a0, a1), (b_plus, b_minus), -contrast, -contrast),
            "targets": {"chsh_s": r[f"s_{run}"]},
            "sigma": {"chsh_s": shared.quadrature(r[f"s_{run}_sigma"], r[f"s_{previous}_sigma"])},
            "meta": {"printed": f"event-based S of the run started {run}", "statistical_sigma": r[f"s_{run}_sigma"],
                     "characterisation_sigma": r[f"s_{previous}_sigma"], "contrast_from_run": previous, "loopholes_open": "none claimed"},
        })

    probes = [{"inputs": _inputs(a, b, zz, xx, fa, fb), "n": {"chsh_s": 1}} for a, b, zz, xx, fa, fb in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
