#!/usr/bin/env python3
"""Checks of modules/galactic_field.py: P6 around the Sun and around a pair of stars in the Galaxy's field.

Nothing here is scored and no scored number is read.  Inputs: the two estimates of the Galaxy's field at the Sun
that the eval's source gives (data/cassini-quadrupole/hees2016.yaml: external_field_min/max; the eval passes
the first), the Sun's GM from the harness, this row's a0 from its two fitted cosmological numbers.

(a) Q2 from the module: equation (5) of its docstring (after the integration by parts).
(b) Q2 from equation (4) directly, with NO integration by parts: the density of P6,
        rho = -div[(nu - 1) g_N] / (4 pi G),
    with the divergence taken by central differences in spherical coordinates, then
        Q2 = 3 G Integral d^3r rho P2(xi) / r^3.
    (a) and (b) share the postulate and the multipole expansion and nothing else.
(c) The reviewer's independent evaluation of Milgrom's integral as printed in Hees et al. 2016, read from
    review/q2_external_field_check.out (lines 'fluid4d'), not typed.
(d) Arithmetic check on a printed table: with the a0 of Hees et al.'s Table 2, row nu-hat_1 (this row's
    function), -q = -2 Q2 sqrt(GM) / (3 a0^1.5) against the two printed values (read from the data file).
(e) The pair of stars: the borrowed flux integral with this row's nu against its two limits,
    nu(g_Ni/a0) for an isolated pair and nu_e (1 + K_e/3), K_e = d ln nu / d ln y at the Galaxy's Newtonian
    field, for a pair far inside the Galaxy's field; and the saturated value for the two fields the wide-binary
    evals pass (read from their data files).

    python3 theories/fluid4d/derivations/13_galactic_field.py > theories/fluid4d/derivations/13_output.txt
"""
import math
import os
import pathlib
import re
import sys

import numpy as np
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[3]
HERE = pathlib.Path(__file__).resolve().parents[1]
os.environ.setdefault("PE_THEORIES", str(ROOT / "theories"))
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "sdk" / "python"))
sys.path.insert(0, str(HERE / "modules"))
from harness import constants as harness_constants          # noqa: E402
import galactic_field as field                                # noqa: E402
import medium                                                 # noqa: E402

C, PARSEC, GM_SUN, AU = (float(harness_constants.CONSTANTS[name][0]) for name in ("c", "pc", "GM_sun", "au"))
parameters = {p["name"]: p["value"] for p in yaml.safe_load((HERE / "observables.d" / "cosmology.yaml").read_text())["parameters"]}
hubble = parameters["H0_km_s_mpc"] * 1e3 / (1e6 * PARSEC)
a0 = C * hubble * math.sqrt(1 - parameters["Omega_m"]) / (2 * math.pi)
source = yaml.safe_load((ROOT / "data" / "cassini-quadrupole" / "hees2016.yaml").read_text())


def direct(gm, g_ne, a0, inner=1.0e-2, outer=1.0e4, panels_per_efold=6, step=1.0e-5):
    """Equation (4): Q2 = 3 G Integral rho P2 / r^3, rho by numerical divergence.  F = (nu - 1) g_N."""
    r_m = math.sqrt(gm / a0)

    def flux_r(r, xi):                      # r^2 F_r
        g_sun = gm / r ** 2
        magnitude = np.sqrt(g_sun ** 2 + g_ne ** 2 - 2.0 * g_sun * g_ne * xi)
        return r ** 2 * field.excess_of(magnitude / a0) * (-g_sun + g_ne * xi)

    def flux_theta(r, xi):                  # sin(theta) F_theta, with e_hat = cos(theta) r_hat - sin(theta) theta_hat
        g_sun = gm / r ** 2
        magnitude = np.sqrt(g_sun ** 2 + g_ne ** 2 - 2.0 * g_sun * g_ne * xi)
        return field.excess_of(magnitude / a0) * (-g_ne) * (1.0 - xi ** 2)

    edges = np.linspace(math.log(inner), math.log(outer), int(panels_per_efold * math.log(outer / inner)) + 1)
    xi = field.COSINE[None, :]
    total = 0.0
    for left, right in zip(edges[:-1], edges[1:]):
        log_r = 0.5 * (right - left) * field.NODE + 0.5 * (right + left)
        weight = 0.5 * (right - left) * field.NODE_WEIGHT
        r = r_m * np.exp(log_r)[:, None]
        dr = step * r
        divergence = (flux_r(r + dr, xi) - flux_r(r - dr, xi)) / (2 * dr) / r ** 2 \
            - (flux_theta(r, xi + step) - flux_theta(r, xi - step)) / (2 * step) / r
        # Q2 = 3 G Int rho P2 / r^3 * 2 pi r^2 dr dxi,  rho = -div F / (4 pi G)   =>   -(3/2) Int div F P2 dxi d(ln r)
        total += float(np.sum(weight[:, None] * field.COSINE_WEIGHT[None, :] * divergence * 0.5 * (3 * xi ** 2 - 1)))
    return -1.5 * total


print(f"this row's a0 = {a0:.4e} m/s^2;  r_M = sqrt(GM_sun/a0) = {math.sqrt(GM_SUN / a0) / AU:.0f} AU")
reviewer = {}
for line in (ROOT / "review" / "q2_external_field_check.out").read_text().splitlines():
    if line.startswith("fluid4d"):
        reviewer[float(re.search(r"g_e=(\S+)", line).group(1))] = float(re.search(r"Q2=(\S+)", line).group(1))
print("(a)-(c)  the Sun's quadrupole Q2, 1/s^2")
print(f"{'g_e m/s^2':>10s} {'g_Ne/a0':>8s} {'(a) module, eq. 5':>18s} {'(b) direct, eq. 4':>18s} {'(b)/(a) - 1':>12s} {'(c) reviewer':>13s} {'(a)/(c) - 1':>12s} {'(a) finer grid':>15s}")
for key in ("external_field_min_m_s2", "external_field_max_m_s2"):
    g_e = float(source[key])
    g_ne = field.galaxy_newtonian_field(g_e, a0)
    module_value = field.quadrupole(GM_SUN, g_ne, a0)
    finer = field.quadrupole(GM_SUN, g_ne, a0, inner=3e-3, outer=1e5, panels_per_efold=12)
    direct_value = direct(GM_SUN, g_ne, a0)
    theirs = reviewer.get(g_e)
    print(f"{g_e:10.2e} {g_ne / a0:8.4f} {module_value:18.5e} {direct_value:18.5e} {direct_value / module_value - 1:12.1e} "
          f"{theirs:13.3e} {module_value / theirs - 1:12.1e} {finer:15.5e}")
print("    the reviewer's a0 for this row is 8.94e-11 (three digits), so agreement is expected to about 1e-3")

table = source["table2_nu_hat_1"]
print("(d)  arithmetic against Hees et al. 2016, Table 2, row nu-hat_1 (a0 of that row; printed eta is rounded)")
for label, key in (("min", "external_field_min_m_s2"), ("max", "external_field_max_m_s2")):
    a0_paper = float(table["a0_m_s2"])
    g_ne = field.galaxy_newtonian_field(float(source[key]), a0_paper)
    q2 = field.quadrupole(GM_SUN, g_ne, a0_paper)
    print(f"    g_e {label}: -q here {2 * q2 * math.sqrt(GM_SUN) / (3 * a0_paper ** 1.5):.4f}, printed {table[label]['minus_q']};"
          f"  Q2 here {q2:.3e}, printed {table[label]['q2_s2']:.2e}")

print("(e)  a pair of stars: the borrowed flux integral with this row's nu and a0")
nu = medium.response
for name in ("chae2023", "banik2024"):
    data = yaml.safe_load((ROOT / "data" / "wide-binaries" / f"{name}.yaml").read_text())
    if "external_field_in_a0" in data:
        g_e = float(data["external_field_in_a0"]) * float(data["a0_m_s2_of_the_paper"])
    else:
        g_e = next(float(value) for key, value in data.items() if key.startswith("external_field") and key.endswith("m_s2"))
    y_e = field.mond_field.newtonian_equivalent(g_e / a0, nu)
    slope = (math.log(nu(y_e * 1.0001)) - math.log(nu(y_e / 1.0001))) / (2 * math.log(1.0001))
    limit = float(nu(y_e)) * (1 + slope / 3)
    print(f"    {name}: g_e = {g_e:.3e} = {g_e / a0:.3f} a0, g_Ne = {y_e:.4f} a0; ratio at g_Ni = 1e-4 a0: "
          f"{field.mond_field.boost(1e-4, y_e, nu):.5f}; limit nu_e (1 + K_e/3) = {limit:.5f}; "
          f"at g_Ni = 1e4 a0: {field.mond_field.boost(1e4, y_e, nu):.6f} (isolated law: {float(nu(1e4)):.6f})")
