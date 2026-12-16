#!/usr/bin/env python3
"""The natural alternative to P6's function, now that P5 says "collisionless": an isothermal halo.

A referee's question to version 0.5: if the dark component is cold, collisionless and relaxed, why is it not
in its maximum-entropy state, rho_d = rho_0 exp(-(Phi - Phi_0) / sigma^2), instead of following a fitting
function nu chosen among four?  This script builds that alternative with no number per galaxy and scores it
on the dev split of galaxies/sparc-rotation-curves, the split on which nu was chosen.

THE ALTERNATIVE (spherical approximation, as in derivations/07):
  - sigma^2 = sqrt(G M_b a0) / 2, with M_b the galaxy's whole visible mass (stars at the given mass-to-light
    ratios plus gas) and a0 the model's own (from Lambda).  This is the flat part of P6: v_f^4 = G M_b a0.
  - the halo is isothermal in the total potential:  d ln(rho_d)/dr = -G [M_b(<r) + M_d(<r)] / (sigma^2 r^2);
  - its central density is set by one universal number kappa, the central surface density in units of
    a0 / (2 pi G):  rho_0 r_c = kappa a0 / (2 pi G),  r_c^2 = 9 sigma^2 / (4 pi G rho_0).
    kappa is fitted here, once, to the dev split.  (Without it: a singular isothermal sphere, which around
    a point mass is the 'additive' candidate of derivations/03 and was rejected there.)
  - v^2(r) = v_visible^2(r) + G M_d(<r) / r.

THE RULE, written before the first run: compare chi2/dof on the dev split, scored by the harness as in
derivations/03, with P6's function at the model's a0 (4.74; derivations/10_output.txt).
  - If the isothermal halo with its one fitted number is NOT WORSE (chi2/dof <= 4.74), version 0.6 should
    replace the chosen function by it: a physical statement and one fitted number in place of a function
    chosen among four, with a different prediction for the scatter of the acceleration relation.
  - If it is worse, P6's function stays a choice, and this file records that the natural alternative fails.
Nothing in version 0.5's scored answers depends on this script.

    python3 theories/fluid4d/derivations/12_isothermal_alternative.py > theories/fluid4d/derivations/12_output.txt
"""
import math
import pathlib
import sys

import numpy as np
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from harness import constants as harness_constants, evalspec, scoring          # noqa: E402

C, G, PARSEC, GM_SUN = (float(harness_constants.CONSTANTS[name][0]) for name in ("c", "G", "pc", "GM_sun"))
KPC, MPC, KM = 1e3 * PARSEC, 1e6 * PARSEC, 1e3
SOLAR_MASS = GM_SUN / G
parameters = {p["name"]: p["value"] for p in yaml.safe_load(
    (pathlib.Path(__file__).resolve().parents[1] / "observables.d" / "cosmology.yaml").read_text())["parameters"]}
hubble = parameters["H0_km_s_mpc"] * KM / MPC
a0 = C * hubble * math.sqrt(1 - parameters["Omega_m"]) / (2 * math.pi)


def visible(inputs):
    """Radii (m), squared speed of the visible matter (m^2/s^2) and the whole visible mass (kg)."""
    radius = np.asarray(inputs["radius_kpc"], dtype=float) * KPC
    gas, disk, bulge = (np.asarray(inputs[key], dtype=float) * KM for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    squared = gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    stars = inputs["upsilon_disk"] * (inputs["luminosity_1e9lsun"] - inputs["bulge_luminosity_1e9lsun"]) \
        + inputs["upsilon_bulge"] * inputs["bulge_luminosity_1e9lsun"]
    mass = (stars + inputs["helium_factor"] * inputs["hi_mass_1e9msun"]) * 1e9 * SOLAR_MASS
    return radius, squared, mass


def isothermal_speed(inputs, kappa):
    radius, squared, mass = visible(inputs)
    sigma2 = 0.5 * math.sqrt(G * mass * a0)
    rho_0 = kappa ** 2 * a0 ** 2 / (9 * math.pi * G * sigma2)
    enclosed_visible = np.maximum(squared, 0.0) * radius / G                 # spherical equivalent at the data radii

    def visible_mass(r):
        if r <= radius[0]:
            return enclosed_visible[0] * (r / radius[0]) ** 3                # uniform inside the first point
        return float(np.interp(r, radius, enclosed_visible))                # constant beyond the last point

    grid = np.geomspace(radius[0] * 1e-3, radius[-1] * 1.001, 1500)
    log_density, dark = 0.0, 4 / 3 * math.pi * grid[0] ** 3 * rho_0
    dark_at = np.empty_like(grid)
    dark_at[0] = dark
    for i in range(len(grid) - 1):                                           # midpoint rule on a fine logarithmic grid
        r, step = grid[i], grid[i + 1] - grid[i]
        slope_u = -G * (visible_mass(r) + dark) / (sigma2 * r * r)
        slope_m = 4 * math.pi * r * r * rho_0 * math.exp(log_density)
        r_mid, u_mid, m_mid = r + step / 2, log_density + slope_u * step / 2, dark + slope_m * step / 2
        log_density += -G * (visible_mass(r_mid) + m_mid) / (sigma2 * r_mid * r_mid) * step
        dark += 4 * math.pi * r_mid * r_mid * rho_0 * math.exp(u_mid) * step
        dark_at[i + 1] = dark
    total = squared + G * np.interp(radius, grid, dark_at) / radius
    return np.sqrt(np.maximum(total, KM ** 2)) / KM


def nu_speed(inputs):
    radius, squared, _ = visible(inputs)
    g_newton = np.abs(squared) / radius
    boosted = squared / -np.expm1(-np.sqrt(np.maximum(g_newton / a0, 1e-12)))
    return np.sqrt(np.maximum(boosted, KM ** 2)) / KM


evaluation = evalspec.load("galaxies/sparc-rotation-curves")


def chi2_per_dof(predict):
    answers = {case["id"]: {"outputs": {"v_circ_kms": predict(case["inputs"]).tolist()}} for case in evaluation.cases}
    score = scoring.score_eval(evaluation, answers)["dev"]
    return score["chi2"] / score["dof"], score["closeness"]


reference, closeness = chi2_per_dof(nu_speed)
print(f"dev split of galaxies/sparc-rotation-curves; a0 = {a0:.3e} m/s^2")
print(f"P6's function nu at the model's a0:            chi2/dof {reference:.2f}   closeness {100 * closeness:.1f}%")
results = []
for kappa in (0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.4, 2.0, 3.0, 5.0, 10.0, 30.0):
    value, closeness = chi2_per_dof(lambda inputs: isothermal_speed(inputs, kappa))
    results.append((value, kappa, closeness))
    print(f"isothermal halo, kappa = {kappa:5.2f}:                chi2/dof {value:.2f}   closeness {100 * closeness:.1f}%")
best = min(results)
print(f"best kappa on this grid: {best[1]} with chi2/dof {best[0]:.2f}")
print("by the rule:", "NOT WORSE: the isothermal halo should replace the chosen function at 0.6" if best[0] <= reference
      else "WORSE: P6's function stays a choice; the maximum-entropy halo with these two relations does not describe the dev split as well")
