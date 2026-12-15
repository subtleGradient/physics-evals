#!/usr/bin/env python3
"""PR-003 of the asymmetric-tensor preregistration registry, evaluated as far as the data allow.

Registered (empirical/prereg/registry.jsonl, 2026-12-15):
  quantity       radius beyond which stacked excess tangential shear vanishes, v_flat = 200 km/s
  predicted      R_max = v_rot / H0 = 2.8 Mpc (H0 = 71.4 km/s/Mpc)
  decision rule  FAIL if stacked weak lensing around isolated galaxies with v_flat = 200 +- 30 km/s shows the
                 MOND-like excess surface density continuing at >= 3 sigma beyond 1.5 R_max = 4.2 Mpc, or shows it
                 already consistent with zero (3-sigma upper limit below half the inner-profile extrapolation)
                 inside 0.5 R_max = 1.4 Mpc.

Data: Brouwer et al. 2021, Fig. 3 (data/kids-brouwer2021/Fig-3_*): excess surface density in 15 radial bins,
0.035-2.6 Mpc, for isolated KiDS-bright lenses in four stellar-mass bins, with covariance.  The profile is
summarised as v^2 = 4 G DeltaSigma R (constant for an isothermal profile), averaged with the covariance in
three ranges.  The two heaviest bins have lensing speeds inside 200 +- 30 km/s.

    python3 evals/galaxies/prereg/pr003_lensing_extent.py
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import evalspec  # noqa: E402

H0 = 71.4            # km/s/Mpc, the value of the registration


def weighted_mean(values, cov):
    inverse = np.linalg.inv(cov)
    ones = np.ones(values.size)
    norm = ones @ inverse @ ones
    return float(ones @ inverse @ values / norm), float(1.0 / np.sqrt(norm))


def main():
    ctx = evalspec.BuildContext(ROOT / "evals/galaxies/kids-lensing-rar")
    kids = ctx.pack_module("_kids")
    paper = kids.paper_values(ctx)
    cov_all = kids.read_covariance(ctx.data("kids-brouwer2021/Fig-3_Lensing-rotation-curves_Massbins_covmatrix.txt"), 4, 15)
    print("PR-003  extent of the anomalous lensing signal (Brouwer et al. 2021, Fig. 3)")
    clause_two, decidable_one = [], []
    for index in range(4):
        radius, esd, _ = kids.read_profile(ctx.data(f"kids-brouwer2021/Fig-3_Lensing-rotation-curves_Massbin-{index + 1}.txt"))
        factor = 4.0 * kids.GM_SUN / kids.PC_M ** 2 * radius * 1e6 * kids.PC_M / 1e6        # DeltaSigma -> (km/s)^2
        v2 = esd * factor
        cov = cov_all[index * 15:(index + 1) * 15, index * 15:(index + 1) * 15] * np.outer(factor, factor)
        inner = radius < paper["isolation_reliable_radius_mpc"]
        inner_v2, inner_error = weighted_mean(v2[inner], cov[np.ix_(inner, inner)])
        speed = float(np.sqrt(inner_v2))
        r_max = speed / H0
        middle = (~inner) & (radius < 0.5 * r_max)
        beyond = radius > 1.5 * r_max
        middle_v2, middle_error = weighted_mean(v2[middle], cov[np.ix_(middle, middle)])
        selected = abs(speed - 200.0) <= 30.0
        print(f"  mass bin {index + 1} (log M_gal = {paper['mean_log10_galaxy_mass_msun_per_bin'][index]}): lensing speed inside 0.3 Mpc "
              f"{speed:.0f} km/s{' [in 200 +- 30]' if selected else ''}; R_max = {r_max:.2f} Mpc; data reach {radius.max():.2f} Mpc")
        print(f"      0.3 Mpc to 0.5 R_max ({middle.sum()} points): v^2 = {middle_v2:.0f} +- {middle_error:.0f} (km/s)^2, "
              f"{middle_v2 / middle_error:.1f} sigma, {middle_v2 / inner_v2:.2f} +- {middle_error / inner_v2:.2f} of the inner level; "
              f"3-sigma upper limit {(middle_v2 + 3 * middle_error) / inner_v2:.2f} of the inner level")
        print(f"      points beyond 1.5 R_max = {1.5 * r_max:.2f} Mpc: {int(beyond.sum())}")
        if selected:
            clause_two.append((middle_v2 + 3.0 * middle_error) / inner_v2 < 0.5)
            decidable_one.append(bool(beyond.any()))
    print("clause 'already consistent with zero inside 0.5 R_max':", "TRIGGERED (FAIL)" if any(clause_two) else "not triggered")
    print("clause 'continues at >= 3 sigma beyond 1.5 R_max':", "decidable" if any(decidable_one) else "NOT DECIDABLE, the data end at 2.6 Mpc")
    print("OUTCOME:", "FAIL" if any(clause_two) else "UNDECIDED (no failure in the part that can be tested)")
    print("Caveat: beyond 0.3 Mpc the authors estimate that missed satellites raise the signal by about 30%.")


if __name__ == "__main__":
    main()
