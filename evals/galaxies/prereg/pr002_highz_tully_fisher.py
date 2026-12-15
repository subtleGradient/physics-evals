#!/usr/bin/env python3
"""PR-002 of the asymmetric-tensor preregistration registry, evaluated as registered.

Registered (empirical/prereg/registry.jsonl, 2026-12-15):
  quantity       BTFR zero-point shift in log10(M_bar) at fixed v_flat, z = 0.9 and z = 2.3, relative to z = 0
  predicted      +0.279 dex at z = 0.9 and +0.519 dex at z = 2.3   (a0(z) = a0/(1+z), v^4 = a0(z) G M_bar)
  decision rule  FAIL if the measured shift between z = 0 and z = 0.9 differs from +0.279 dex by more than
                 0.15 dex, or the shift to z = 2.3 differs from +0.519 dex by more than 0.20 dex.

Two measurements are reported:
  (a) the published one: Uebler et al. 2017 (KMOS3D), Delta b of the baryonic relation against the local
      relation of Lelli et al. 2016 at the local slope 3.75 (data/kmos3d-ubler2017/paper_values.yaml);
  (b) ours, from the published per-galaxy table (VizieR J/ApJ/842/121) against the SPARC galaxies of
      Lelli et al. 2019 (data/sparc/BTFR_Lelli2019.mrt), at slope 4 and at slope 3.75, with the local sample
      restricted to the velocity range of the distant one.

    python3 evals/galaxies/prereg/pr002_highz_tully_fisher.py
"""
import importlib.util
import math
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[3]
PREDICTED = {"z09": (0.279, 0.15), "z23": (0.519, 0.20)}


def read_kmos3d():
    rows = []
    for line in (ROOT / "data/kmos3d-ubler2017/Ubler2017_KMOS3D_TFR.tsv").read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        try:
            rows.append([float(field) for field in line.split("\t")])
        except ValueError:
            continue
    table = np.array(rows)
    _, first = np.unique(table[:, 0], return_index=True)          # the VizieR file repeats one row
    return table[first]


def read_local():
    spec = importlib.util.spec_from_file_location("btfr_build", ROOT / "evals/galaxies/sparc-btfr/build.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    rows = [row for row in module.read_btfr(ROOT / "data/sparc/BTFR_Lelli2019.mrt") if row["v_flat"] > 0]
    return np.array([row["log_mb"] for row in rows]), np.array([row["v_flat"] for row in rows])


def zero_point(log_m, v, slope):
    y = log_m - slope * np.log10(v)
    return y.mean(), y.std(ddof=1) / math.sqrt(y.size), y.size


def judge(label, shift, error):
    predicted, tolerance = PREDICTED[label]
    verdict = "FAIL" if abs(shift - predicted) > tolerance else "PASS"
    print(f"    {label}: measured {shift:+.3f} +- {error:.3f} dex, predicted {predicted:+.3f} +- {tolerance:.2f}: "
          f"difference {shift - predicted:+.3f} dex -> {verdict}")
    return verdict


def main():
    paper = {k: v["value"] for k, v in yaml.safe_load((ROOT / "data/kmos3d-ubler2017/paper_values.yaml").read_text())["values"].items()}
    verdicts = []
    print("PR-002  baryonic Tully-Fisher zero-point shift at fixed velocity")
    print("(a) published: Uebler et al. 2017, against Lelli et al. 2016 at slope 3.75")
    error = paper["zero_point_fit_uncertainty_dex"]
    for label in ("z09", "z23"):
        verdicts.append(judge(label, paper["btfr_shift_vs_local_dex"][label], error))
    print("    same, without the authors' pressure-support correction:")
    for label in ("z09", "z23"):
        verdicts.append(judge(label, paper["btfr_shift_without_pressure_support_dex"][label], error))

    table = read_kmos3d()
    z, log_mb, v = table[:, 1], table[:, 3], table[:, 4]
    low, high = z < 1.1, z > 2.0
    local_m, local_v = read_local()
    same_range = local_v >= v.min()
    print(f"(b) recomputed: {table.shape[0]} KMOS3D galaxies ({low.sum()} at z < 1.1, mean z {z[low].mean():.2f}; "
          f"{high.sum()} at z > 2, mean z {z[high].mean():.2f}); local: {same_range.sum()} SPARC galaxies with v_flat >= {v.min():.0f} km/s")
    for slope in (4.0, paper["btfr_fixed_slope"]):
        here, here_error, _ = zero_point(local_m[same_range], local_v[same_range], slope)
        print(f"  slope {slope}:")
        for label, chosen in (("z09", low), ("z23", high)):
            there, there_error, _ = zero_point(log_mb[chosen], v[chosen], slope)
            verdicts.append(judge(label, there - here, math.hypot(there_error, here_error)))
    print("OUTCOME:", "FAIL" if all(v == "FAIL" for v in verdicts) else "NOT UNANIMOUS (see lines above)")
    print("Caveats: KMOS3D velocities are maximum modelled circular velocities including a pressure-support term, not")
    print("flat velocities; gas masses come from scaling relations; the samples are massive star-forming discs.")


if __name__ == "__main__":
    main()
