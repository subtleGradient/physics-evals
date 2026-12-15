"""SPARC loading shared by the galaxy evals.

Selection follows the radial-acceleration-relation papers (McGaugh, Lelli &
Schombert 2016; Lelli et al. 2017): quality flag 1 or 2, inclination >= 30 deg,
and only points whose velocity error is at most 10% of the velocity.
"""
import io
import math
import zipfile

import numpy as np

UPSILON_DISK, UPSILON_BULGE = 0.5, 0.7       # adopted 3.6 micron mass-to-light ratios, Msun/Lsun
ML_SCATTER_DEX = 0.11                         # population-synthesis scatter adopted in the RAR papers
MIN_POINTS = 5


def read_sample(path):
    """Table 1 of Lelli+2016 -> {name: {...}}  (fixed-width, after the last dashed line)."""
    lines = path.read_text().splitlines()
    start = max(index for index, line in enumerate(lines) if line.startswith("-----")) + 1
    sample = {}
    for line in lines[start:]:
        if not line.strip():
            continue
        fields = line[11:].split()
        sample[line[:11].strip()] = {
            "hubble_type": int(fields[0]), "distance_mpc": float(fields[1]), "e_distance_mpc": float(fields[2]),
            "distance_method": int(fields[3]), "inclination_deg": float(fields[4]), "e_inclination_deg": float(fields[5]),
            "luminosity_1e9lsun": float(fields[6]), "r_eff_kpc": float(fields[8]), "disk_scale_length_kpc": float(fields[10]),
            "hi_mass_1e9msun": float(fields[12]), "v_flat_kms": float(fields[14]), "e_v_flat_kms": float(fields[15]),
            "quality": int(fields[16]),
        }
    return sample


def read_rotmod(zip_path):
    """{name: array with columns R, Vobs, errV, Vgas, Vdisk, Vbul, SBdisk, SBbul}"""
    curves = {}
    with zipfile.ZipFile(zip_path) as archive:
        for member in archive.namelist():
            if not member.endswith("_rotmod.dat"):
                continue
            name = member.split("/")[-1][: -len("_rotmod.dat")]
            curves[name] = np.loadtxt(io.StringIO(archive.read(member).decode()), comments="#", ndmin=2)
    return curves


def baryonic_speed(v_gas, v_disk, v_bulge):
    """Newtonian circular speed of the visible matter; components may be negative (outward pull)."""
    squared = v_gas * np.abs(v_gas) + UPSILON_DISK * v_disk * np.abs(v_disk) + UPSILON_BULGE * v_bulge * np.abs(v_bulge)
    return np.sign(squared) * np.sqrt(np.abs(squared))


def correlated_fraction(row, table):
    """Per-galaxy fully correlated fractional velocity error (see the eval README).

    inclination:  dV/V = d(inc) / tan(inc)
    distance:     dV/V = (1/2) dD/D            (V_bar^2 scales as D at fixed angular radius)
    mass-to-light: dV/V = (1/2) * stellar share of V_bar^2 * ln(10) * 0.11 dex
    The factor 1/2 is the Newtonian response; theories with a weaker response
    to mass are treated generously by the same amount.
    """
    inclination = math.radians(row["inclination_deg"])
    term_i = math.radians(row["e_inclination_deg"]) / math.tan(inclination)
    term_d = 0.5 * row["e_distance_mpc"] / row["distance_mpc"]
    v_gas, v_disk, v_bulge = table[:, 3], table[:, 4], table[:, 5]
    stars = UPSILON_DISK * v_disk ** 2 + UPSILON_BULGE * v_bulge ** 2
    total = np.abs(v_gas * np.abs(v_gas)) + stars
    share = float(np.median(stars / np.where(total > 0, total, 1.0)))
    term_ml = 0.5 * share * math.log(10.0) * ML_SCATTER_DEX
    return math.sqrt(term_i ** 2 + term_d ** 2 + term_ml ** 2)


def galaxies(ctx):
    """Selected galaxies: [(name, sample row, table of selected points)], sorted by name."""
    sample = read_sample(ctx.data("sparc/SPARC_Lelli2016c.mrt"))
    curves = read_rotmod(ctx.data("sparc/Rotmod_LTG.zip"))
    chosen = []
    for name in sorted(curves):
        row = sample[name]
        if row["quality"] > 2 or row["inclination_deg"] < 30.0:
            continue
        table = curves[name]
        keep = (table[:, 1] > 0) & (table[:, 2] / table[:, 1] <= 0.10)
        table = table[keep]
        if table.shape[0] < MIN_POINTS:
            continue
        chosen.append((name, row, table))
    return chosen


def inputs_of(row, table):
    return {
        "radius_kpc": table[:, 0].tolist(),
        "v_gas_kms": table[:, 3].tolist(),
        "v_disk_kms": table[:, 4].tolist(),
        "v_bulge_kms": table[:, 5].tolist(),
        "upsilon_disk": UPSILON_DISK,
        "upsilon_bulge": UPSILON_BULGE,
        "sb_disk_lsun_pc2": table[:, 6].tolist(),
        "sb_bulge_lsun_pc2": table[:, 7].tolist(),
        "distance_mpc": row["distance_mpc"],
        "inclination_deg": row["inclination_deg"],
        "luminosity_1e9lsun": row["luminosity_1e9lsun"],
        "disk_scale_length_kpc": row["disk_scale_length_kpc"],
        "hi_mass_1e9msun": row["hi_mass_1e9msun"],
        "hubble_type": row["hubble_type"],
    }
