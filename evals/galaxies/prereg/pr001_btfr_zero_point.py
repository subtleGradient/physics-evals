#!/usr/bin/env python3
"""PR-001 of the asymmetric-tensor preregistration registry, evaluated as registered.

Registered (empirical/prereg/registry.jsonl, 2026-12-15):
  quantity       BTFR zero-point A at fixed slope 4, M_bar = A v_flat^4
  predicted      A = 1/(G a0) = 68.2 Msun (km/s)^-4  for a0 = c H0/(2 pi), H0 = 71.4 km/s/Mpc
  decision rule  FAIL if the zero-point fitted to SPARC galaxies with slope fixed at 4 (gas mass x 1.33,
                 stellar M/L = 0.5 at 3.6 micron) satisfies |log10(A_obs / 68.2)| > 0.11.

Data: data/sparc/BTFR_Lelli2019.mrt, the 123 galaxies with a flat velocity.
The registration does not say how the zero-point is to be fitted; three estimators are reported.

    python3 evals/galaxies/prereg/pr001_btfr_zero_point.py
"""
import importlib.util
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
PREDICTED, BAND = 68.2, 0.11


def load_btfr():
    spec = importlib.util.spec_from_file_location("btfr_build", ROOT / "evals/galaxies/sparc-btfr/build.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return [row for row in module.read_btfr(ROOT / "data/sparc/BTFR_Lelli2019.mrt") if row["v_flat"] > 0]


def main():
    rows = load_btfr()
    log_m = np.array([row["log_mb"] for row in rows])
    e_log_m = np.array([row["e_log_mb"] for row in rows])
    v = np.array([row["v_flat"] for row in rows])
    e_v = np.array([row["e_v_flat"] for row in rows])
    y = log_m - 4.0 * np.log10(v)
    sigma = np.hypot(e_log_m, 4.0 * e_v / (v * math.log(10.0)))
    weight = 1.0 / sigma ** 2
    estimates = {
        "unweighted mean": (y.mean(), y.std(ddof=1) / math.sqrt(y.size)),
        "error-weighted mean": ((weight * y).sum() / weight.sum(), 1.0 / math.sqrt(weight.sum())),
        "median": (float(np.median(y)), 1.2533 * y.std(ddof=1) / math.sqrt(y.size)),
    }
    print(f"PR-001  BTFR zero-point at slope 4, {y.size} SPARC galaxies (Lelli et al. 2019)")
    print(f"predicted A = {PREDICTED} Msun (km/s)^-4; FAIL if |log10(A_obs/{PREDICTED})| > {BAND}")
    verdicts = []
    for name, (value, error) in estimates.items():
        offset = value - math.log10(PREDICTED)
        verdict = "FAIL" if abs(offset) > BAND else "PASS"
        verdicts.append(verdict)
        print(f"  {name:20s} A_obs = {10 ** value:5.1f}   log10(A_obs/{PREDICTED}) = {offset:+.3f} +- {error:.3f}   {verdict}")
    print(f"scatter of log A about its mean: {y.std(ddof=1):.3f} dex")
    print("OUTCOME:", "FAIL" if all(v == "FAIL" for v in verdicts) else ("PASS" if all(v == "PASS" for v in verdicts) else "DEPENDS ON ESTIMATOR"))


if __name__ == "__main__":
    main()
