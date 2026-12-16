#!/usr/bin/env python3
"""What holds the dark component where P6 puts it?  (The reviewer's objection to the first wording of 0.5.)

Up to the first commits of 0.5, P5 said the dark component is the medium's excitation with a pressure P(X)
near its equilibrium, a fluid with one velocity at each point that is pressureless to first order (Scherrer
2004; derivations/02).  P6 puts that component in a static halo around visible matter.  A pressureless
fluid has no static equilibrium in a gravitational field, so the two postulates contradicted each other as
worded.  This script works out the two ways the component could be held, and what each implies.

 (1) By the pressure that P(X) does have at second order.  With P = P0 + P2 (X - X0)^2 and X = X0 (1 + eps):
     rho_exc = 4 Q eps, p / c^2 = Q eps^2 (Q = P2 X0^2 / c^2), so p = kappa rho^2 with
     kappa = c^2 eps1 / (4 rho_mean), eps1 the departure from equilibrium today at the mean density.
     Hydrostatic equilibrium of p = kappa rho^2 is a polytrope of index 1: laplacian(rho) = -k^2 (rho + rho_visible),
     k^2 = 2 pi G / kappa, whatever the mass: every halo ends at or inside R = pi / k
     = pi (c / H0) sqrt(eps1 / (3 Omega_d)).  The cosmology cells need the component to dilute as a^-3 back
     to matter-radiation equality at least, which needs eps(z_eq) <= 1, that is eps1 <= (1 + z_eq)^-3.
     So cosmology bounds the size of every halo of such a condensate.  Printed below; then the counted
     lensing eval is asked, on its dev split, whether halos that end there can describe it.
 (2) By random motions.  A collisionless component can sit in P6's profile if its velocity dispersion
     satisfies the Jeans equation d(rho_d sigma^2)/dr = -rho_d g with g = nu g_N.  Printed below: the
     dispersion needed, and the pressure-to-density ratio w = sigma^2 / c^2 it means for the expansion.

Inputs read: Omega_m, H0, N_eff from observables.d/cosmology.yaml; omega_b h^2 from the dev data of
cosmology/planck2018-acoustic-scale; c, G, hbar, k_B, pc, T_cmb, GM_sun from harness/constants.py; the dev
split of galaxies/kids-lensing-rar through the harness (its targets are read: this is a test of a variant
the model does NOT use, and it tunes nothing the model answers with).

    python3 theories/fluid4d/derivations/09_what_holds_the_dark_component.py > theories/fluid4d/derivations/09_output.txt
"""
import json
import math
import pathlib
import subprocess
import sys

import numpy as np
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
from harness import constants as harness_constants, evalspec, scoring          # noqa: E402
from pe_lensing import lensing_ratio                                             # noqa: E402

C, G, HBAR, K_B, PARSEC, T_CMB, GM_SUN = (float(harness_constants.CONSTANTS[name][0])
                                           for name in ("c", "G", "hbar", "k_B", "pc", "T_cmb", "GM_sun"))
KPC, MPC, KM = 1e3 * PARSEC, 1e6 * PARSEC, 1e3
parameters = {p["name"]: p["value"] for p in yaml.safe_load(
    (pathlib.Path(__file__).resolve().parents[1] / "observables.d" / "cosmology.yaml").read_text())["parameters"]}
omega_b_h2 = json.loads(subprocess.run([str(ROOT / "pe"), "dev-data", "cosmology/planck2018-acoustic-scale"],
                                       capture_output=True, text=True, check=True).stdout)["cases"][0]["inputs"]["omega_b_h2"]
hubble = parameters["H0_km_s_mpc"] * KM / MPC
omega_m = parameters["Omega_m"]
a0 = C * hubble * math.sqrt(1 - omega_m) / (2 * math.pi)
rho_crit = 3 * hubble ** 2 / (8 * math.pi * G)
omega_d = omega_m - omega_b_h2 / (parameters["H0_km_s_mpc"] / 100) ** 2
rho_photons = math.pi ** 2 / 15 * (K_B * T_CMB) ** 4 / (HBAR ** 3 * C ** 5)               # black body, as mass density
rho_radiation = rho_photons * (1 + 7 / 8 * (4 / 11) ** (4 / 3) * parameters["N_eff"])
z_equality = omega_m * rho_crit / rho_radiation - 1


def nu(y):
    return 1.0 / -np.expm1(-np.sqrt(y))


print("(1) Held by the pressure of P(X): a polytrope of index 1, p = kappa rho^2.")
eps1_max = (1 + z_equality) ** -3
radius_max = math.pi * (C / hubble) * math.sqrt(eps1_max / (3 * omega_d))
print(f"    matter-radiation equality of the fitted cosmology: 1 + z_eq = {1 + z_equality:.0f}")
print(f"    dust back to equality needs eps1 <= (1 + z_eq)^-3 = {eps1_max:.2e}")
print(f"    every halo then ends at or inside R = pi (c/H0) sqrt(eps1 / (3 Omega_d)) <= {radius_max / KPC:.0f} kpc, whatever its mass")
print(f"    sound speed of the condensate at the mean density today: c sqrt(eps1 / 2) <= {C * math.sqrt(eps1_max / 2) / KM:.2f} km/s")
print(f"    dark mass that a visible point mass M induces on its own (no other condensate bound to it): (pi/2 - 1) M = {math.pi / 2 - 1:.2f} M")
print("    The lensing eval galaxies/kids-lensing-rar (counted; dev split, which holds all of its 29 points) reaches 285 kpc.")
evaluation = evalspec.load("galaxies/kids-lensing-rar")
case = evaluation.cases[0]
g_bar = np.asarray(case["inputs"]["g_bar_m_s2"], dtype=float)
mass = np.asarray(case["inputs"]["baryonic_mass_msun"], dtype=float)
radius = np.sqrt(mass * GM_SUN / g_bar)
law = g_bar * lensing_ratio(1.0 / np.sqrt(g_bar / a0), lambda r: nu(1.0 / r ** 2))


def score(prediction):
    result = scoring.score_eval(evaluation, {case["id"]: {"outputs": {"g_lens_m_s2": list(map(float, prediction))}}})["all"]
    return result["chi2"], result["dof"], result["verdict"]


chi2, dof, verdict = score(law)
print(f"    the model's law (what the cell answers): chi2/dof {chi2 / dof:.2f}, {verdict}; radii of the points {radius.min() / KPC:.0f} to {radius.max() / KPC:.0f} kpc")
outside = radius > radius_max
print(f"    points outside {radius_max / KPC:.0f} kpc: {int(outside.sum())} of {len(radius)}")
# The most generous confined halo: inside R it does whatever the law does; outside R everything is enclosed, the
# lens is a point mass (4/pi times its Newtonian pull) and the enclosed dark mass is free, one number per mass bin.
best = np.array(law)
numbers = 0
for value in sorted(set(mass)):
    chosen = outside & (mass == value)
    if chosen.any():
        numbers += 1
        grid = np.geomspace(1.0, 300.0, 600)
        costs = []
        for total in grid:
            trial = np.array(best)
            trial[chosen] = 4 / math.pi * total * g_bar[chosen]
            costs.append(score(trial)[0])
        best[chosen] = 4 / math.pi * grid[int(np.argmin(costs))] * g_bar[chosen]
        print(f"        lenses of {value:.2e} Msun: best enclosed total mass {grid[int(np.argmin(costs))]:.1f} times the visible")
chi2, dof, verdict = score(best)
print(f"    halos that end at {radius_max / KPC:.0f} kpc, with {numbers} fitted masses and the law's own values inside: chi2/dof {chi2 / (dof - numbers):.2f} "
      f"(chi2 {chi2:.1f}, {dof} points, {numbers} numbers fitted to them), harness verdict without the fitted numbers counted: {verdict}")
print("    So the condensate of versions up to 0.4 is not the component of P6: its halos cannot reach where the lensing is measured.")

print("\n(2) Held by random motions: the dispersion P6's profile needs around a visible point mass (isotropic Jeans equation).")
print(f"    {'M_vis Msun':>11s} {'r kpc':>7s} {'v_circ km/s':>12s} {'sigma km/s':>11s} {'sigma/v_circ':>13s} {'w = sigma^2/c^2':>16s}")
for visible in (1e10, 1e11):
    r = np.geomspace(1 * KPC, 3e5 * KPC, 60001)
    g_n = visible * GM_SUN / r ** 2
    g = nu(g_n / a0) * g_n
    dark_mass = (nu(g_n / a0) - 1.0) * g_n * r ** 2 / G
    rho_d = np.gradient(dark_mass, r) / (4 * np.pi * r ** 2)
    integrand = rho_d * g
    tail = np.concatenate((np.cumsum((0.5 * (integrand[1:] + integrand[:-1]) * np.diff(r))[::-1])[::-1], [0.0]))
    sigma = np.sqrt(tail / rho_d)
    for r_kpc in (10, 30, 100, 300, 1000):
        i = int(np.argmin(np.abs(r - r_kpc * KPC)))
        v = math.sqrt(g[i] * r[i])
        print(f"    {visible:11.0e} {r_kpc:7d} {v / KM:12.1f} {sigma[i] / KM:11.1f} {sigma[i] / v:13.3f} {(sigma[i] / C) ** 2:16.1e}")
print("    Far out sigma -> v_f / sqrt(2).  w is a few times 1e-7: the expansion cannot tell such a component from dust.")
print("    So P5 and P6 are compatible if the component is collisionless and cold with that dispersion.  The model does not")
print("    derive the dispersion, nor why the component settles into the profile of P6; it no longer claims a condensate.")
