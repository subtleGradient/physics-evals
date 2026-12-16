#!/usr/bin/env python3
"""A bound the model puts on distant discs, checked on the KMOS3D table that is on this machine.

THE BOUND.  With nu(y) >= y^(-1/2) (true of P6's function for every y) the circular speed obeys
v^2(r) >= r sqrt(a0 g_N(r)), which tends to sqrt(G M a0) far outside any finite visible mass M.  So the
largest circular speed of a galaxy cannot be below its asymptotic one:

    v_max >= v_f = (G M_bar a0)^(1/4),     whatever the galaxy's size and shape.

In this model a0 is made of Lambda and is the same at every redshift.  The other candidate of the charged
1-bit choice, a0 tied to the expansion rate, gives a0(z) = c H(z) / 2 pi and a bound that rises with redshift.
The registered reading of the asymmetric-tensor manuscripts (evals/galaxies/prereg, PR-002) is a0 / (1 + z).

WHAT THIS IS NOT.  Not a prediction of the speeds: that needs each galaxy's size, which the table does not
give.  Not a scored eval.  The table's speed is the "maximum modelled circular velocity" of Uebler et al.
(2017), which includes their pressure-support correction; if a modelled curve was still rising at the last
measured radius the tabulated maximum is below the true one and the bound does not apply to it.  The table
has no errors per galaxy: the paper's 0.15 dex on baryonic masses (data/kmos3d-ubler2017/paper_values.yaml,
p. 4) is used, which is 0.0375 dex on v_f, and no error on the speed.

Inputs read: data/kmos3d-ubler2017/Ubler2017_KMOS3D_TFR.tsv (VizieR J/ApJ/842/121 table 3, unmodified) and
paper_values.yaml; Omega_m, H0 from observables.d/cosmology.yaml; c, G, pc, GM_sun from harness/constants.py.

    python3 theories/fluid4d/derivations/08_high_redshift_bound.py > theories/fluid4d/derivations/08_output.txt
"""
import math
import pathlib
import sys

import numpy as np
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from harness import constants as harness_constants          # noqa: E402

C, G, PARSEC = (float(harness_constants.CONSTANTS[name][0]) for name in ("c", "G", "pc"))
GM_SUN = float(harness_constants.CONSTANTS["GM_sun"][0])
parameters = {p["name"]: p["value"] for p in yaml.safe_load(
    (pathlib.Path(__file__).resolve().parents[1] / "observables.d" / "cosmology.yaml").read_text())["parameters"]}
paper = yaml.safe_load((ROOT / "data" / "kmos3d-ubler2017" / "paper_values.yaml").read_text())["values"]
mass_error_dex = paper["mass_uncertainties_dex"]["value"]["baryonic"]

rows = []
for line in (ROOT / "data" / "kmos3d-ubler2017" / "Ubler2017_KMOS3D_TFR.tsv").read_text().splitlines():
    fields = line.split("\t")
    if len(fields) == 6 and fields[0].strip().isdigit():
        rows.append([float(value) for value in fields[1:]])
z, log_stellar, log_baryonic, speed, dispersion = np.array(rows).T

hubble = parameters["H0_km_s_mpc"] * 1e3 / (1e6 * PARSEC)
omega_m = parameters["Omega_m"]
a0 = C * hubble * math.sqrt(1 - omega_m) / (2 * math.pi)
expansion = np.sqrt(omega_m * (1 + z) ** 3 + 1 - omega_m)                # H(z) / H0, radiation neglected
candidates = {
    "a0 from Lambda, constant (this model)": np.full_like(z, a0),
    "a0 = c H(z) / 2 pi (the other candidate of the 1-bit choice)": C * hubble * expansion / (2 * math.pi),
    "a0 = c H0 / 2 pi / (1 + z) (asymmetric-tensor as registered, PR-002)": C * hubble / (2 * math.pi) / (1 + z),
}
error_dex = mass_error_dex / 4
print(f"{len(z)} galaxies read; redshift {z.min():.2f} to {z.max():.2f}; a0 of this model {a0:.3e} m/s^2")
print(f"bound: log10(v_max / v_f) >= 0, v_f = (G M_bar a0)^(1/4); one-galaxy error on v_f from the masses alone: {error_dex:.4f} dex")
bins = {"z < 1.2": z < 1.2, "1.2 < z < 1.9": (z >= 1.2) & (z < 1.9), "z > 1.9": z >= 1.9}
for label, scale in candidates.items():
    margin = np.log10(speed * 1e3) - 0.25 * np.log10(10 ** log_baryonic * GM_SUN * scale)
    print(f"\n{label}")
    print(f"    {'bin':14s} {'n':>4s} {'median margin':>14s} {'below bound':>12s} {'below by > 2 sigma':>19s} {'lowest margin':>14s}")
    for name, chosen in bins.items():
        if chosen.sum():
            m = margin[chosen]
            print(f"    {name:14s} {chosen.sum():4d} {np.median(m):+14.3f} {int((m < 0).sum()):12d} {int((m < -2 * error_dex).sum()):19d} {m.min():+14.3f}")
    print(f"    {'all':14s} {len(z):4d} {np.median(margin):+14.3f} {int((margin < 0).sum()):12d} {int((margin < -2 * error_dex).sum()):19d} {margin.min():+14.3f}")
print("\nReading.  'margin' is log10 of the tabulated speed over the least speed the law allows for that baryonic mass.")
print("A law whose bound is violated by many galaxies, by more than the mass errors, is contradicted by this table;")
print("a law whose bound is met is not thereby confirmed, since any size of disc can raise v_max above v_f.")
