"""Development only. Synthetic curves and the hash-pinned historical scan."""
import math
from argparse import ArgumentParser
from hashlib import sha256
from itertools import groupby
from pathlib import Path

import numpy as np
from predict import Abstain, counts_to_e, fit, forecasts

ROOT = Path(__file__).resolve().parents[5]
DIGEST = "709711e841927292c9923d76f09aee7f6af886dfdcfac8af9502235182365e55"


def historical():
    raw = (ROOT / "data/weihs-1998/scanblue1_R.dat").read_bytes()
    if sha256(raw).hexdigest() != DIGEST:
        raise ValueError("historical data changed")
    lines = [tuple(line.split()) for line in raw.splitlines()[4:] if line.split()]
    assert len(lines) == 42 and lines[27] == lines[28]
    unique = np.array(list(dict.fromkeys(lines)), dtype=float)
    assert unique.shape == (41, 40) and sum(unique[:, 0] == 35) == 2
    # Column switch is the first index, row switch the second.
    m = unique[:, 12:28].reshape(-1, 4, 4)
    pairs = np.array([(m[:, j, i] + m[:, j+2, i+2], m[:, j+2, i] + m[:, j, i+2])
                      for i in range(2) for j in range(2)]).transpose(2, 0, 1)
    assert np.array_equal(pairs.sum(axis=(1, 2)), unique[:, 28])
    assert np.max(abs(counts_to_e(pairs)[0] - unique[:, 29:37:2])) < 0.0011
    return np.column_stack((unique[:, 0], pairs.reshape(-1, 8)))


def synth(extra_phase=0):
    v = np.linspace(-100, 100, 21)
    phases = np.array([0.34, -1.24, 0.88, -1.24 + 0.88 - 0.34 + extra_phase])
    a, b, c = 0.95, 0.84, 0.89
    e = np.cos(0.035*v[:, None] + phases)*[a, b, c, b*c/a]
    return np.column_stack((v, make_counts(e, 1600).reshape(-1, 8)))


def make_counts(e, n, rng=None):
    prob = (1+e)/2
    same = np.rint(prob*n) if rng is None else rng.binomial(n, prob)
    return np.stack((same, n-same), axis=-1)


def score(result, hidden):
    actual, sigma = counts_to_e(hidden)
    diff = actual - result["predicted11"]
    z = diff/sigma
    total = np.diag(sigma**2) + result["covariance11"]
    return float(z @ z), float(diff @ np.linalg.solve(total, diff)), float(abs(z).max())


def check():
    base = synth()
    rc = forecasts(base[:, :7])
    f = rc["factorized"]
    assert abs(f["slope_rad_per_v"] - 0.035) < 1e-5
    assert abs(f["phase11_rad_at_0V"] + 0.7) < 0.002
    assert abs(f["contrast11"] - 0.84*0.89/0.95) < 0.002
    assert np.linalg.eigvalsh(f["covariance11"]).min() > -1e-12
    assert score(f, base[:, 7:])[0] < 0.1 and score(rc["common"], base[:, 7:])[1] > 100
    # Changing only the hidden phase must hurt the score and leave predictions fixed.
    changed = synth(extra_phase=0.1)
    assert forecasts(changed[:, :7]) == rc
    assert score(f, changed[:, 7:])[1] > 30
    # Voltage units and translated origins should not affect the predicted samples.
    alt = base[:, :7].copy()
    alt[:, 0] = 1000*alt[:, 0] + 321
    np.testing.assert_allclose(fit(alt)["predicted11"], f["predicted11"], atol=1e-10)
    assert "abstain" in rc["independent"]
    impossible = base[:, :7].copy()
    impossible[:, 1:3] = make_counts(0.5*np.cos(0.035*base[:, 0] + 0.34), 1600)
    assert forecasts(impossible)["factorized"]["abstain"] == "nonphysical predicted contrast"
    invalid = [base, base[:, :8], base[:4, :7], np.vstack((base, base[0]))[:, :7]]
    for i in (0, 1, 2):
        bad = base[:, :7].copy()
        bad[:, 1:3] = ((800, 800), (-1, 100), (0, 0))[i]
        invalid.append(bad)
    for trial in invalid:
        assert "abstain" in forecasts(trial)["factorized"]
    print("Checks passed: synthetic phase, contrast, covariance, wrong phase, units, "
          "leakage, invalid counts, weak denominator, unphysical prediction.")


def benchmark(name, data):
    calibration, hidden = data[:, :7].copy(), data[:, 7:].copy()
    results = forecasts(calibration)
    print(f"{name}, {len(hidden)} voltages including repeats")
    print("model      slope(rad/V) phase11(0V,rad) V11    train_chi2 strict_chi2 propagated_chi2 max_abs_z")
    for key, r in results.items():
        if "abstain" in r:
            print(key, "abstain,", r["abstain"])
            continue
        print(f"{key:10} {r['slope_rad_per_v']:.7f} {r['phase11_rad_at_0V']:14.6f} "
              f"{r['contrast11']:.6f} {r['training_chi2']:10.3f}",
              *(f"{x:11.3f}" for x in score(r, hidden)))
    return results["factorized"]


def residuals(data, result):
    actual, sigma = counts_to_e(data[:, 7:])
    pred = np.asarray(result["predicted11"])
    noise = np.sqrt(np.diag(result["covariance11"]))
    print("Historical predictions and strict residuals in file order")
    print("V,observed11,predicted11,shot_sd,calibration_sd,strict_z")
    for row in zip(data[:, 0], actual, pred, sigma, noise, (actual-pred)/sigma):
        print(",".join(f"{value:.8g}" for value in row))


def bootstrap(data, result, draws, seed):
    """Conditional count model. Refit 00, 01, 10 on each draw. No 11 refit."""
    rng = np.random.default_rng(seed)
    v = data[:, 0]
    t = result["slope_rad_per_v"]*v + result["phase11_rad_at_0V"]
    contrast = result["contrast11"]
    if contrast < 0.03:
        raise Abstain("contrast too small for negative power control")
    scenarios = np.array([result["predicted11"], (contrast - 0.03)*np.cos(t),
                          contrast*np.cos(t + 0.10)])
    train_n = data[:, 1:7].reshape(-1, 3, 2).sum(axis=-1).astype(int)
    test_n = data[:, 7:].sum(axis=-1).astype(int)
    observed = score(result, data[:, 7:])[1]
    stats = []
    signed_means = []
    for _ in range(draws):
        train = make_counts(np.asarray(result["calibration"]), train_n, rng)
        hidden = make_counts(scenarios, test_n, rng)
        try:
            fitted = fit(np.column_stack((v, train.reshape(-1, 6))))
        except (Abstain, np.linalg.LinAlgError):
            continue
        stats.append([score(fitted, x)[1] for x in hidden])
        signed_means.append(np.mean(counts_to_e(hidden[0])[0] - fitted["predicted11"]))
    print(f"Bootstrap seed {seed}, {len(stats)}/{draws} usable fits")
    if len(stats) < 0.95*draws:
        print("Inconclusive, >5% failed recalibration.")
        return
    null, amplitude, phase = np.asarray(stats).T
    null.sort()
    # Every null and both alternatives share calibration per draw.
    def p_upper(value):
        return (1 + len(null) - null.searchsorted(value, side="left")) / (1 + len(null))

    p = p_upper(observed)
    se = math.sqrt(p*(1-p)/len(null))
    print(f"Conditional null tail {p:.5f} (approx MC SE {se:.5f})")
    print("Conditional rejection fractions at 1% for injected faults")
    for tag, values in [("contrast -0.03", amplitude), ("phase +0.10 rad", phase)]:
        rate = np.mean(p_upper(values) <= 0.01)
        print(f"  {tag}: {rate:.4f}")

    # Selected after reading the historical residuals. Descriptive only.
    residual = counts_to_e(data[:, 7:])[0] - result["predicted11"]
    runs = (sum(1 for _ in items) for negative, items in groupby(residual < 0) if negative)
    run = max(runs, default=0)
    tail = (1 + np.sum(np.abs(signed_means) >= abs(residual.mean()))) / (1 + len(null))
    print(f"Post hoc: {np.sum(residual < 0)} below, longest negative run {run}, "
          f"mean {residual.mean():.6f}, null SD {np.std(signed_means):.6f}, "
          f"two-sided tail {tail:.5f} (unadjusted).")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--draws", type=int, default=0)
    args = parser.parse_args()
    check()
    benchmark("Synthetic rounded", synth())
    benchmark("Synthetic phase fault +0.1 rad", synth(extra_phase=0.1))
    data = historical()
    factorized = benchmark("Historical, retrospective", data)
    if args.draws:
        bootstrap(data, factorized, args.draws, 2207001)
    benchmark("Historical sensitivity, omit 35 V", data[data[:, 0] != 35])
    residuals(data, factorized)
