#!/usr/bin/env python3
"""Where the redshift trend of the residuals comes from.  WRITTEN AFTER THE FIRST RUN of the eval, because every
row that uses the size showed the same thing: the discs at z > 1.8 are about 0.11 dex slower, relative to the
prediction, than the discs at z < 1.2.  Nothing here is scored and nothing here feeds the eval.

It uses only the eval's inputs and targets (no theory): residual = log10(v_measured / v_baryon_outer), the
mismatch a visible-matter-only calculation leaves.

    python3 evals/galaxies/kmos3d-peak-speed/band_split.py > evals/galaxies/kmos3d-peak-speed/band_split.out
"""
import math
import sys
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import constants, evalspec  # noqa: E402

KPC = 1e3 * float(constants.CONSTANTS["pc"][0])
BANDS = (("z<1.2", 0.0, 1.2), ("1.2-1.8", 1.2, 1.8), ("z>1.8", 1.8, 9.9))


def main():
    cases = evalspec.load("galaxies/kmos3d-peak-speed").cases
    z = np.array([case["inputs"]["redshift"] for case in cases])
    speed = np.array([case["targets"]["v_flat_kms"] for case in cases])
    baryon = np.array([case["inputs"]["v_baryon_outer_kms"] for case in cases])
    stars = np.array([case["inputs"]["stellar_mass_msun"] for case in cases])
    gas = np.array([case["inputs"]["gas_mass_msun"] for case in cases])
    radius = np.array([case["inputs"]["radius_outer_kpc"] for case in cases])
    pressure = 2.0 * np.array([case["meta"]["sigma_log10_terms"]["pressure"] for case in cases])     # log10(v_circ / v_rot)
    residual = np.log10(speed / baryon)
    log_g = np.log10((baryon * 1e3) ** 2 / (radius * KPC))
    variants = {
        "visible matter, as given": residual,
        "stars only (all gas removed)": np.log10(speed / (baryon * np.sqrt(stars / (stars + gas)))),
        "as given, without the pressure-support correction (v_rot instead of v_circ)": residual - pressure,
    }
    print("Mean of log10(v_measured / v_Newton of the visible matter) per redshift band, and high minus low:\n")
    for label, values in variants.items():
        means = []
        for name, lo, hi in BANDS:
            chosen = (z >= lo) & (z < hi)
            means.append((values[chosen].mean(), values[chosen].std(ddof=1) / math.sqrt(chosen.sum()), chosen.sum()))
        split, error = means[2][0] - means[0][0], math.hypot(means[0][1], means[2][1])
        print(f"  {label}")
        print("     " + "   ".join(f"{name}: {mean:+.3f} +- {sem:.3f} ({count})" for (name, _, _), (mean, sem, count) in zip(BANDS, means))
              + f"   split {split:+.3f} +- {error:.3f}")
    print("\nMedians per band (z<1.2, 1.2-1.8, z>1.8):")
    for label, values, form in (("gas fraction", gas / (stars + gas), "{:.2f}"), ("log10 Newtonian acceleration at 2.2 R_d [m/s^2]", log_g, "{:.2f}"),
                                ("pressure-support correction log10(v_circ / v_rot)", pressure, "{:.3f}")):
        print(f"  {label}: " + ", ".join(form.format(np.median(values[(z >= lo) & (z < hi)])) for _, lo, hi in BANDS))
    print("\nInside each band, the residual against the Newtonian acceleration (correlation, least-squares slope):")
    for name, lo, hi in BANDS:
        chosen = (z >= lo) & (z < hi)
        print(f"  {name}: r = {np.corrcoef(log_g[chosen], residual[chosen])[0, 1]:+.2f}, slope {np.polyfit(log_g[chosen], residual[chosen], 1)[0]:+.2f}")
    print("  (An error of the mass alone produces a slope of -0.5 here and an error of the size alone -0.25, because both\n"
          "   enter the acceleration and the residual: this correlation is NOT by itself evidence of an acceleration law.)")
    design = np.c_[np.ones(len(z)), log_g - np.median(log_g), (z >= 1.8).astype(float), ((z >= 1.2) & (z < 1.8)).astype(float)]
    coefficients = np.linalg.lstsq(design, residual, rcond=None)[0]
    print(f"\nOne slope in acceleration for all bands plus a step per band: slope {coefficients[1]:+.3f}, step of 1.2-1.8 {coefficients[3]:+.3f}, "
          f"step of z>1.8 {coefficients[2]:+.3f} dex")
    print("  (so part of the visible-matter split goes with the higher accelerations of the distant discs, which any law whose\n"
          "   boost falls with acceleration follows.  This slope is the steepest the data allow and is steepened by the errors;\n"
          "   the rows' own laws are shallower here and keep a split of -0.11 to -0.13: see diagnostics.out.)")

    document = yaml.safe_load((ROOT / "data" / "kmos3d-ubler2017" / "peak_speed_values.yaml").read_text())["values"]
    more = yaml.safe_load((ROOT / "data" / "kmos3d-ubler2017" / "table1_medians.yaml").read_text())["values"]
    mass = more["table1_median_log_baryonic_mass_msun"]["value"]
    size = document["table1_median_effective_radius_5000A_kpc"]["value"]
    peak = document["table1_median_peak_circular_speed_kms"]["value"]
    expected = 0.5 * ((mass["z23"][0] - mass["z09"][0]) - math.log10(size["z23"][0] / size["z09"][0]))
    seen = math.log10(peak["z23"][0] / peak["z09"][0])
    print("\nCross-check with no matching at all, from the medians printed in the paper's Table 1 (all 135 galaxies):")
    print(f"  Newtonian scaling sqrt(M / R) of the medians from z ~ 0.9 to z ~ 2.3: {expected:+.3f} dex; medians of the measured peak speed: {seen:+.3f} dex;"
          f" split {seen - expected:+.3f} dex")


if __name__ == "__main__":
    main()
