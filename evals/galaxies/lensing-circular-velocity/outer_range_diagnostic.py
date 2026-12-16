"""NOT SCORED.  What the two nested columns of Table 2 of Mistele et al. (2024) imply for 300-1000 kpc alone.

The paper averages V_c(R) over radial bins with weights 1/sigma_i^2 (Sect. 3.2), once over 50 < R < 300 kpc
(value A, error a) and once over 50 < R < 1000 kpc (value C, error c).  IF the printed errors are the plain
errors of such weighted means for independent bins, a = (sum_inner w_i)^-1/2 and c = (sum_all w_i)^-1/2, then
the weighted mean B over the outer bins alone (300 to 1000 kpc) follows by algebra:

    w = c^2 / a^2,      B = (C - w A) / (1 - w),      b = c / sqrt(1 - w).

The paper does not say that the errors were computed that way.  Neighbouring radial bins are correlated by the
deprojection (the paper's Appendix B; the covariance is not published), and if the printed errors include
that, w and B are off by an unknown amount.  Rounding of the printed numbers (0.1 km/s) moves B by up to
about 3 km/s.  This is therefore a diagnostic, not data: it is printed so that a reader can see what the
comparison beyond 0.3 Mpc would look like, and what the full Table 1 with its covariance would settle.

Run from the repository root:  python3 evals/galaxies/lensing-circular-velocity/outer_range_diagnostic.py
"""
import math
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[3]


def main():
    document = yaml.safe_load((ROOT / "data/mistele2024/paper_values.yaml").read_text(encoding="utf-8"))
    rows = {(row["sample"], row["r_max_kpc"], row["log10_mb_msun"]): row for row in document["table2"]}
    print("sample  log10Mb   A(50-300)      C(50-1000)     w      B(300-1000) implied   B/A")
    ratios, weights = [], []
    for (sample, r_max, mass), inner in sorted(rows.items(), key=lambda item: item[1]["row"]):
        if r_max != 300 or sample == "All":
            continue
        outer = rows[(sample, 1000, mass)]
        a, c = inner["e_v_flat_kms"], outer["e_v_flat_kms"]
        w = c * c / (a * a)
        value = (outer["v_flat_kms"] - w * inner["v_flat_kms"]) / (1.0 - w)
        error = c / math.sqrt(1.0 - w)
        ratio = value / inner["v_flat_kms"]
        # error of the ratio for independent A and B
        ratio_error = ratio * math.hypot(error / value, a / inner["v_flat_kms"])
        ratios.append(ratio)
        weights.append(1.0 / ratio_error ** 2)
        print(f"{sample}     {mass:5.2f}   {inner['v_flat_kms']:6.1f} +- {a:4.1f}   {outer['v_flat_kms']:6.1f} +- {c:4.1f}   {w:4.2f}   "
              f"{value:6.1f} +- {error:4.1f}        {ratio:4.2f} +- {ratio_error:4.2f}")
    mean = sum(r * w for r, w in zip(ratios, weights)) / sum(weights)
    chi2 = sum((r - mean) ** 2 * w for r, w in zip(ratios, weights))
    print(f"weighted mean of B/A over the seven samples: {mean:4.2f} +- {sum(weights) ** -0.5:4.2f}   "
          f"(chi2 about the mean {chi2:.1f} for 6 dof)")
    print("for reference, between the bin-centre geometric means 134 kpc (inner six bins) and 620 kpc (outer four):")
    print(f"  a flat curve gives 1.00; a point mass alone gives sqrt(134/620) = {math.sqrt(133.5 / 619.8):4.2f}")


if __name__ == "__main__":
    main()
