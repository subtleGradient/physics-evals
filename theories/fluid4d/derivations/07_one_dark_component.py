#!/usr/bin/env python3
"""One statement of the dark component, used by cosmology (P5) and by galaxies (P6), with its numbers.

THE STATEMENT.  The only dark component is the medium's conserved excitation (P5).  Its mean density is
rho_mean = (Omega_m - Omega_b) rho_crit and dilutes as a^-3.  Where visible matter is in equilibrium the
component is displaced toward it, and P6 says by how much:

    rho_d(x) - rho_mean = div[ (nu(|g_N|/a0) - 1) g_N ] / (4 pi G),     g_N = the Newtonian field of the visible matter.

The extra attraction of P6 is the gravity of that density through Einstein's equations, and nothing else.

WHAT IS SHOWN HERE (numbers printed below; nothing is scored; no module reads this file):
 (a) the density and enclosed mass of the component around SPARC galaxies of the dev split, and around a
     visible mass of cluster size;
 (c) that Poisson's equation with rho_visible + rho_d returns nu g_N and no more: the component's gravity
     is the response, so it is not counted twice (exact in spherical symmetry, checked numerically);
 (e) what the tie of a0 to Lambda gives when run from galaxies to cosmology;
 (d) that the displacement is a divergence, so the cosmic mean is untouched (P5: the elements are conserved),
     and what that conservation costs: a halo that follows the law out to radius r has drawn its excess from
     a territory of radius R_t(r), and territories cannot overlap.  This is a budget that can fail.
WHAT IS NOT SHOWN, and stays a failure of the model (README, Known failures 1):
 (b) there is no time-dependent equation.  The scored cosmology cells need only the mean density and that it
     is pressureless (derivations/02); they do not need growth.  But the same fluid, if it is cold and
     pressureless, clusters on its own before visible matter has condensed, and nothing here shows that it
     then relaxes to the displaced equilibrium above rather than to halos of its own.

Inputs are read, not typed: Omega_m and H0 from observables.d/cosmology.yaml; the baryon density from the
dev data of cosmology/planck2018-acoustic-scale (the eval supplies it as an input); SPARC galaxies from the
dev split of galaxies/sparc-rotation-curves.  Constants c, G, parsec and GM_sun from harness/constants.py (solar mass = GM_sun / G).
The visible masses of the illustrative rows (1e10 ... 1e14 solar masses) are round numbers, not measurements.

    python3 theories/fluid4d/derivations/07_one_dark_component.py > theories/fluid4d/derivations/07_output.txt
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
from harness import constants as harness_constants          # noqa: E402


def constant(name):
    return float(harness_constants.CONSTANTS[name][0])


def dev_data(eval_id):
    return json.loads(subprocess.run([str(ROOT / "pe"), "dev-data", eval_id], capture_output=True, text=True, check=True).stdout)


C, G, PARSEC = constant("c"), constant("G"), constant("pc")
SOLAR_MASS = constant("GM_sun") / G
parameters = {p["name"]: p["value"] for p in yaml.safe_load(
    (pathlib.Path(__file__).resolve().parents[1] / "observables.d" / "cosmology.yaml").read_text())["parameters"]}
omega_b_h2 = dev_data("cosmology/planck2018-acoustic-scale")["cases"][0]["inputs"]["omega_b_h2"]
KPC, MPC, KM = 1e3 * PARSEC, 1e6 * PARSEC, 1e3

hubble = parameters["H0_km_s_mpc"] * KM / MPC
a0 = C * hubble * math.sqrt(1 - parameters["Omega_m"]) / (2 * math.pi)
rho_crit = 3 * hubble ** 2 / (8 * math.pi * G)
omega_b = omega_b_h2 / (parameters["H0_km_s_mpc"] / 100) ** 2
omega_d = parameters["Omega_m"] - omega_b
rho_mean = omega_d * rho_crit
cosmic_ratio = omega_d / omega_b


def nu(y):
    return 1.0 / -np.expm1(-np.sqrt(y))


print("Inputs read: Omega_m =", parameters["Omega_m"], " H0 =", parameters["H0_km_s_mpc"], "km/s/Mpc  omega_b h^2 =", omega_b_h2)
print(f"a0 = c^2 sqrt(Lambda/3) / 2 pi = {a0:.3e} m/s^2")
print(f"Omega_b = {omega_b:.4f}   Omega_d = Omega_m - Omega_b = {omega_d:.4f}   cosmic dark-to-visible ratio = {cosmic_ratio:.2f}")
print(f"mean density of the dark component today = {rho_mean:.3e} kg/m^3")

# --- (c) the component's gravity IS the response: Poisson with rho_visible + rho_d gives nu g_N -------------------
print("\n(c) No double counting.  A spherical visible mass (Hernquist profile, G M = 1, scale 1, a0 = 0.05 in those units):")
radius = np.geomspace(1e-3, 1e3, 200001)
g_newton = 1.0 / (radius + 1.0) ** 2                                    # G M(<r) / r^2 of a Hernquist sphere
excess_field = (nu(g_newton / 0.05) - 1.0) * g_newton
density = np.gradient(radius ** 2 * excess_field, radius) / (4 * np.pi * radius ** 2)          # div[(nu-1) g_N] / 4 pi G
mass = np.concatenate(([0.0], np.cumsum(0.5 * (density[1:] * radius[1:] ** 2 + density[:-1] * radius[:-1] ** 2) * np.diff(radius) * 4 * np.pi)))
mass += radius[0] ** 2 * excess_field[0]                                # the part inside the first grid point
recovered = g_newton + mass / radius ** 2
worst = np.max(np.abs(recovered / (nu(g_newton / 0.05) * g_newton) - 1.0))
print(f"    integrate rho_d numerically, add its Newtonian pull to g_N, compare with nu g_N: largest relative difference {worst:.1e}")
print("    So the rotation and lensing answers, which use nu g_N, already contain the component's gravity once, and a halo")
print("    added on top would count it twice.  (In a disc nu g_N is not exactly the gradient of a potential; the exact")
print("    statement is Poisson's equation with the density above, and the scored cells use the algebraic form.  Not computed here.)")

# --- (a) around SPARC galaxies of the dev split ---------------------------------------------------------------------
print("\n(a) The component around SPARC galaxies (dev split; spherical equivalent: M(<r) = v^2 r / G).")
print("    The three dev galaxies with the largest last measured radius and the three with the smallest, among those with 8 points or more.")
cases = [case for case in dev_data("galaxies/sparc-rotation-curves")["cases"] if len(case["inputs"]["radius_kpc"]) >= 8]
cases.sort(key=lambda case: case["inputs"]["radius_kpc"][-1])
print(f"    {'galaxy':12s} {'r_last':>7s} {'M_vis(<r)':>10s} {'M_d(<r)':>10s} {'M_d/M_vis':>9s} {'rho_d(r_last)':>14s} {'rho_d/mean':>11s}")
print(f"    {'':12s} {'kpc':>7s} {'Msun':>10s} {'Msun':>10s} {'':>9s} {'kg/m^3':>14s} {'':>11s}")
for case in cases[:3] + cases[-3:]:
    inputs = case["inputs"]
    r = np.asarray(inputs["radius_kpc"]) * KPC
    gas, disk, bulge = (np.asarray(inputs[key]) * KM for key in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    squared = gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)
    g_n = np.maximum(squared, 1.0) / r
    dark_mass = (nu(g_n / a0) - 1.0) * g_n * r ** 2 / G
    rho_d = np.gradient(dark_mass, r) / (4 * np.pi * r ** 2)
    solar = SOLAR_MASS
    print(f"    {case['id']:12s} {r[-1] / KPC:7.1f} {squared[-1] * r[-1] / G / solar:10.2e} {dark_mass[-1] / solar:10.2e} "
          f"{dark_mass[-1] / (squared[-1] * r[-1] / G):9.2f} {rho_d[-1]:14.2e} {rho_d[-1] / rho_mean:11.1e}")
print(f"    The cosmic ratio is {cosmic_ratio:.2f}: inside the last measured radius these galaxies hold less or more than their cosmic share,")
print("    and the densities are 10^4 to 10^6 times the cosmic mean: the component is strongly concentrated, not a small perturbation.")

# --- isolated visible masses, to the radii of the lensing evals and of a cluster ------------------------------------
print("\n    An isolated visible point mass M_vis (round numbers, not measurements).  M_d(<r) = [nu(y) - 1] M_vis, y = G M_vis / (r^2 a0).")
print(f"    {'M_vis Msun':>11s} {'r kpc':>7s} {'y':>9s} {'M_d/M_vis':>10s} {'over cosmic ratio':>18s} {'territory R_t Mpc':>18s}")
for visible, radii in ((1e10, (30, 300, 1000, 2000)), (1e11, (30, 300, 1000, 2000)), (1e13, (300, 1000)), (1e14, (1000, 2000))):
    for r_kpc in radii:
        r = r_kpc * KPC
        y = G * visible * SOLAR_MASS / (r ** 2 * a0)
        ratio = float(nu(y) - 1.0)
        territory = (3 * ratio * visible * SOLAR_MASS / (4 * math.pi * rho_mean) + r ** 3) ** (1 / 3)
        print(f"    {visible:11.0e} {r_kpc:7d} {y:9.2e} {ratio:10.2f} {ratio / cosmic_ratio:18.2f} {territory / MPC:18.2f}")
print("    Rows of 1e13 and 1e14: the visible mass of a group and of a cluster, as a point.  At 1 to 2 Mpc the law gives the")
print(f"    cluster {float(nu(G * 1e14 * SOLAR_MASS / ((1000 * KPC) ** 2 * a0)) - 1):.1f} to {float(nu(G * 1e14 * SOLAR_MASS / ((2000 * KPC) ** 2 * a0)) - 1):.1f} times its visible mass in dark component, below the cosmic ratio {cosmic_ratio:.1f}.")
print("    If clusters hold about the cosmic share (the usual finding; no cluster data are on this machine), the law is short there.")

# --- (d) conservation: the budget -------------------------------------------------------------------------------------
print("\n(d) Conservation (P5).  The excess is a divergence, so its integral over any volume is a surface term and the cosmic mean")
print("    is unchanged: what a halo gains, its surroundings lose, and the density cannot go below zero.  The last column above is")
print("    the radius R_t of the sphere of mean density that holds what the halo has gathered inside r.  Territories cannot overlap.")
print("    In the low-acceleration regime a galaxy of flat speed v_f holds v_f^2 r / G inside r.  With n galaxies per volume the")
print("    law can hold out to a mean radius r_h only if   sum over galaxies of n v_f^2 r_h  <=  G rho_mean = (3 / 8 pi) Omega_d H0^2 :")
bound = G * rho_mean * MPC ** 2 / KM ** 2                                 # (km/s)^2 per Mpc^2
print(f"        r_h * sum(n v_f^2)  <=  {bound:.0f} (km/s)^2 / Mpc^2     [from the two fitted numbers and the baryon density]")
print("    Examples (the number densities are round numbers; the census of galaxies is not on this machine):")
for speed in (100, 200):
    for density_per_mpc3 in (1e-3, 3e-3, 1e-2):
        print(f"        all galaxies at v_f = {speed} km/s, n = {density_per_mpc3:.0e} / Mpc^3:  the law must fail beyond r_h = {bound / (density_per_mpc3 * speed ** 2) * 1e3:8.0f} kpc")
print("    This is the consequence of the one statement that neither MOND (no budget) nor a halo model (its own profile) shares:")
print("    the lensing acceleration relation must fall below the response law at a radius fixed by Omega_d and by the velocity")
print("    function of galaxies.  The lensing evals here reach 285 kpc (galaxies/kids-lensing-rar, counted) and about 2 Mpc")
print("    (galaxies/lensing-rar-deprojected, shown; its eval.yaml says isolation is uncertain beyond 0.3 Mpc) and see no break.")
print("    Their lenses are isolated: no neighbour above a tenth of their stellar mass within 3 to 4 Mpc (the evals' eval.yaml).")
print("    By the table above a lens of 1e11 solar masses that follows the law to 2 Mpc has emptied a territory of about 5 Mpc,")
print("    so for such lenses the budget is close to spent at the edge of the data: the law cannot continue much farther.")

# --- (e) the tie a0(Lambda) run backwards ---------------------------------------------------------------------------
print("\n(e) The tie run backwards.  a0 = c^2 sqrt(Lambda/3) / 2 pi predicts Lambda from a galactic a0:")
fitted_line = [line.split() for line in (pathlib.Path(__file__).resolve().parent / "03_output.txt").read_text().splitlines()
               if line.split()[:2] == ["bose", "fitted"]][0]
a0_galaxies = float(fitted_line[2])
omega_lambda = (2 * math.pi * a0_galaxies / (C * hubble)) ** 2
print(f"    a0 fitted to the dev split of the SPARC rotation curves with this nu (03_output.txt): {a0_galaxies:.3e} m/s^2")
print(f"    Omega_Lambda = (2 pi a0 / c H0)^2 = {omega_lambda:.2f}   against 1 - Omega_m = {1 - parameters['Omega_m']:.3f} of the fitted cosmology")
print(f"    The model's a0 is {a0 / a0_galaxies - 1:+.0%} from the galaxies' own; squared, the relation misses Lambda by {omega_lambda / (1 - parameters['Omega_m']) - 1:+.0%}.")
