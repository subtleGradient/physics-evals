"""One case: the heights of the second and third acoustic peaks of the CMB temperature spectrum relative to the
first, H2 = D(l2)/D(l1) and H3 = D(l3)/D(l1) (Hu et al. 2001; Page et al. 2003), measured here from the Planck
2018 binned spectrum.

Estimator, fixed in this file: a parabola in l fitted by weighted least squares to the six bins within 90 of a
nominal peak (220, 540, 815); the peak height is the parabola's maximum.  Statistical covariance of (H2, H3) from
4000 Monte Carlo redraws of the bins (independent Gaussian errors, fixed seed).  Systematic: half the spread of
each ratio over windows of 75, 90, 105 and 120, added to the diagonal.  The windows were compared before any theory
was run; 90 was chosen as the widest window in which every parabola fits (chi2 per bin about 1 to 2 for the first
two peaks; the third is 10.6 for 6 bins, see theory_laden)."""
import numpy as np
import yaml

NOMINAL = (220.0, 540.0, 815.0)
HALF, WINDOWS = 90.0, (75.0, 90.0, 105.0, 120.0)
DRAWS, SEED = 4000, 20261220


def load(ctx):
    table = np.loadtxt(ctx.data("planck-2018-tt-binned/COM_PowerSpect_CMB-TT-binned_R3.01.txt"))
    ell, d, lo, hi = table[:, 0], table[:, 1], table[:, 2], table[:, 3]
    return ell, d, 0.5 * (lo + hi)


def parabola_peaks(ell, d, err, half, noise=None):
    heights, positions = [], []
    for k, centre in enumerate(NOMINAL):
        mask = (ell > centre - half) & (ell < centre + half)
        x, y, e = ell[mask] - centre, d[mask].copy(), err[mask]
        if noise is not None:
            y = y + noise[k][: y.size] * e
        design = np.vstack([np.ones_like(x), x, x * x]).T
        weight = 1.0 / e ** 2
        coef = np.linalg.solve(design.T @ (design * weight[:, None]), design.T @ (weight * y))
        heights.append(coef[0] - coef[1] ** 2 / (4 * coef[2]))
        positions.append(centre - coef[1] / (2 * coef[2]))
    return np.array(heights), np.array(positions)


def build(ctx):
    ell, d, err = load(ctx)
    heights, positions = parabola_peaks(ell, d, err, HALF)
    ratios = heights[1:] / heights[0]
    rng = np.random.default_rng(SEED)
    draws = np.array([parabola_peaks(ell, d, err, HALF, noise=rng.normal(size=(3, 16)))[0] for _ in range(DRAWS)])
    stat = np.cov((draws[:, 1:] / draws[:, :1]).T)
    by_window = np.array([parabola_peaks(ell, d, err, w)[0] for w in WINDOWS])
    by_window = by_window[:, 1:] / by_window[:, :1]
    systematic = 0.5 * (by_window.max(axis=0) - by_window.min(axis=0))
    cov = stat + np.diag(systematic ** 2)
    planck = yaml.safe_load(ctx.data("planck-2018/cmb_summary.yaml").read_text(encoding="utf-8"))["planck_2018_vi"]
    case = {
        "id": "planck-2018-tt",
        "inputs": {"omega_b_h2": planck["omega_b_h2"]["value"], "t_cmb_k": 2.7255, "peaks": [2, 3]},
        "targets": {"peak_height_ratios": ratios.tolist()},
        "cov": {"peak_height_ratios": cov.tolist()},
        "meta": {"peak_heights_uk2": heights.tolist(), "peak_positions_l": positions.tolist(),
                 "statistical_sigma": np.sqrt(np.diag(stat)).tolist(), "systematic_sigma": systematic.tolist(),
                 "ratios_by_window": {str(int(w)): r.tolist() for w, r in zip(WINDOWS, by_window)},
                 "input_sigma": {"omega_b_h2": planck["omega_b_h2"]["sigma"]}},
    }
    probes = [{"inputs": {"omega_b_h2": 0.030, "t_cmb_k": 2.7255, "peaks": [2, 3]}, "n": {"peak_height_ratios": 2}},
              {"inputs": {"omega_b_h2": 0.015, "t_cmb_k": 2.7255, "peaks": [2, 3]}, "n": {"peak_height_ratios": 2}}]
    return {"cases": [case], "probe_inputs": probes}
