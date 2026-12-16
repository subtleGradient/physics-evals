#!/usr/bin/env python3
"""The model's own prediction for distant discs, with sizes: a check written BEFORE it was run.

derivations/08 could only bound the speeds of the KMOS3D discs, because the Tully-Fisher table
(Uebler et al. 2017) has no sizes.  The survey's catalogue (Wisnioski et al. 2019, VizieR J/ApJ/886/124
table 5, in ~/Uploads) has H-band effective radii.  With a size, P6 gives a speed and not only a bound.

THE PREDICTION, for each galaxy, from z, M_bar and the effective radius alone:
  - the visible matter is one thin exponential disc of mass M_bar and scale length R_d = R_e / 1.678
    (gas assumed to follow the light; no bulge);
  - its Newtonian rotation curve is Freeman's, v_N^2(r) = 4 pi G Sigma_0 R_d y^2 [I0 K0 - I1 K1](y), y = r / 2 R_d;
  - the model's curve is v^2 = nu(g_N / a0) v_N^2 with g_N = v_N^2 / r and today's a0 (made of Lambda);
  - the number compared with the table's "maximum modelled circular velocity" is the maximum of that curve.
Angular sizes become lengths with the model's own flat expansion (Omega_m, H0 of the manifest).

COMPARED WITH: the same disc with no dark component at all (Newton), and with a0 = c H(z) / 2 pi.

THE RULE, fixed before the first run (this file was committed before 11_output.txt existed):
  - matching the two tables: a galaxy of the Tully-Fisher table is matched to the catalogue entry with
    |dz| <= 0.001 and |d log M*| <= 0.03; galaxies with no match or more than one are left out;
  - statistic: mean and rms of log10(v_observed / v_predicted) in the paper's two bins, z < 1.2 and z > 1.9;
  - the table has no errors per galaxy.  The paper's 0.15 dex on baryonic mass is a scale uncertainty as much
    as a scatter; in speed it is 0.075 dex (v goes as the square root of the mass where Newton holds).
    A law is CONTRADICTED if the absolute mean offset exceeds 0.075 dex in either bin; NOT CONTRADICTED
    otherwise.  Nothing finer is claimed: thick discs (which lower the peak speed by several per cent; not
    computed), bulges, gas more extended than the light, and the authors' pressure-support correction are
    all inside that allowance or are not.
  - this is not a scored eval, and the 1-bit charge on the choice of Lambda does not depend on its outcome.

Inputs read: data/kmos3d-ubler2017/Ubler2017_KMOS3D_TFR.tsv; Wisnioski2019_KMOS3D.tsv under PE_UPLOADS
(default ~/Uploads/31_vizier-catalogs-wd-kross-slacs; its sha256 is printed); Omega_m, H0 from
observables.d/cosmology.yaml; c, G, pc, GM_sun, arcsec from harness/constants.py.

    python3 theories/fluid4d/derivations/11_kmos3d_speeds_from_sizes.py > theories/fluid4d/derivations/11_output.txt
"""
import hashlib
import math
import os
import pathlib
import sys

import numpy as np
import yaml
from scipy.integrate import quad
from scipy.special import i0, i1, k0, k1

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from harness import constants as harness_constants          # noqa: E402

C, G, PARSEC, GM_SUN, ARCSEC = (float(harness_constants.CONSTANTS[name][0]) for name in ("c", "G", "pc", "GM_sun", "arcsec"))
KPC, MPC, KM = 1e3 * PARSEC, 1e6 * PARSEC, 1e3
parameters = {p["name"]: p["value"] for p in yaml.safe_load(
    (pathlib.Path(__file__).resolve().parents[1] / "observables.d" / "cosmology.yaml").read_text())["parameters"]}
hubble = parameters["H0_km_s_mpc"] * KM / MPC
omega_m = parameters["Omega_m"]
a0 = C * hubble * math.sqrt(1 - omega_m) / (2 * math.pi)


def expansion(z):
    return math.sqrt(omega_m * (1 + z) ** 3 + 1 - omega_m)


def angular_diameter_distance(z):
    return C / hubble * quad(lambda x: 1 / expansion(x), 0, z)[0] / (1 + z)


def nu(y):
    return 1.0 / -np.expm1(-np.sqrt(y))


def peak_speed(mass_kg, scale_length, acceleration_scale):
    """Maximum of the circular-speed curve of a thin exponential disc; acceleration_scale None means Newton."""
    y = np.geomspace(0.02, 40.0, 4000)                       # r / (2 R_d): from 0.04 to 80 scale lengths
    r = 2 * scale_length * y
    v2_newton = 2 * G * mass_kg / scale_length * y ** 2 * (i0(y) * k0(y) - i1(y) * k1(y))
    if acceleration_scale is None:
        return math.sqrt(v2_newton.max())
    return math.sqrt((nu(v2_newton / r / acceleration_scale) * v2_newton).max())


tully_fisher = []
for line in (ROOT / "data" / "kmos3d-ubler2017" / "Ubler2017_KMOS3D_TFR.tsv").read_text().splitlines():
    fields = line.split("\t")
    if len(fields) == 6 and fields[0].strip().isdigit():
        tully_fisher.append([float(value) for value in fields])
uploads = pathlib.Path(os.environ.get("PE_UPLOADS", pathlib.Path.home() / "Uploads"))
catalogue_file = uploads / "31_vizier-catalogs-wd-kross-slacs" / "Wisnioski2019_KMOS3D.tsv"
text = catalogue_file.read_bytes()
print("catalogue:", catalogue_file.name, "sha256", hashlib.sha256(text).hexdigest())
lines = text.decode().splitlines()
start = next(i for i, line in enumerate(lines) if line.startswith("recno\tID\tField"))
header = lines[start].split("\t")
catalogue = []
for line in lines[start + 3:]:
    fields = line.split("\t")
    if len(fields) != len(header):
        break
    entry = dict(zip(header, (field.strip() for field in fields)))
    if entry["z"] and entry["M*"] and entry["ReffH"]:
        catalogue.append((entry["ID"], float(entry["z"]), float(entry["M*"]), float(entry["ReffH"])))
print(f"{len(tully_fisher)} galaxies in the Tully-Fisher table, {len(catalogue)} catalogue entries with redshift, mass and size")

matched, none, several = [], 0, 0
for sequence, z, log_stellar, log_baryonic, speed, dispersion in tully_fisher:
    found = [entry for entry in catalogue if abs(entry[1] - z) <= 0.001 and abs(entry[2] - log_stellar) <= 0.03]
    if len(found) == 1:
        matched.append((z, log_baryonic, speed, found[0][3]))
    elif not found:
        none += 1
    else:
        several += 1
print(f"matched one to one: {len(matched)}; no match: {none}; more than one: {several}")

z, log_baryonic, speed, size_arcsec = np.array(matched).T
scale_length = np.array([size * ARCSEC * angular_diameter_distance(redshift) / 1.678 for size, redshift in zip(size_arcsec, z)])
mass = 10 ** log_baryonic * GM_SUN / G
laws = {
    "Newton, visible matter only": lambda redshift: None,
    "this model: nu with a0 from Lambda, constant": lambda redshift: a0,
    "nu with a0 = c H(z) / 2 pi": lambda redshift: C * hubble * expansion(redshift) / (2 * math.pi),
}
# Added AFTER the first run, for comparison only (not one of the three laws of the rule above): the row mond,
# the same function with its a0 fitted to the SPARC dev split, read from its manifest.
mond_a0 = next(p["value"] for p in yaml.safe_load((ROOT / "theories" / "mond" / "theory.yaml").read_text())["parameters"]
               if p["name"] == "a0_m_s2")
laws[f"added after the first run: the row mond, a0 = {mond_a0:.2e} fitted to SPARC"] = lambda redshift: mond_a0
print(f"effective radii: median {np.median(scale_length * 1.678) / KPC:.1f} kpc;  a0 = {a0:.3e} m/s^2;  allowance 0.075 dex")
bins = {"z < 1.2": z < 1.2, "z > 1.9": z > 1.9}
for label, scale in laws.items():
    predicted = np.array([peak_speed(m, length, scale(redshift)) for m, length, redshift in zip(mass, scale_length, z)])
    offset = np.log10(speed * KM / predicted)
    print(f"\n{label}")
    verdicts = []
    for name, chosen in bins.items():
        mean, rms, count = offset[chosen].mean(), offset[chosen].std(ddof=1), int(chosen.sum())
        verdicts.append(abs(mean) > 0.075)
        print(f"    {name:8s} n = {count:3d}   mean log10(v_obs / v_pred) = {mean:+.3f} +- {rms / math.sqrt(count):.3f}   rms {rms:.3f}")
    print("    by the rule:", "CONTRADICTED" if any(verdicts) else "not contradicted")
accel = np.array([peak_speed(m, length, None) ** 2 / (2.15 * length) for m, length in zip(mass, scale_length)]) / a0
print(f"\nNewtonian acceleration at the peak of the disc, in units of a0: median {np.median(accel):.1f}, "
      f"range {accel.min():.1f} to {accel.max():.1f}  (the law's boost in speed is sqrt(nu): {math.sqrt(float(nu(np.median(accel)))):.2f} at the median)")
