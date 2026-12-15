"""SPARC loading, selection and error model shared by the galaxy evals.

Selection: the SPARC science sample (quality flag 1 or 2, inclination >= 30 deg;
Lelli, McGaugh & Schombert 2016, Sect. 3.2.2) and, point by point, a velocity
error of at most 10% of the velocity (convention of the radial-acceleration
papers).  Every adopted number is read from data/sparc/adopted.yaml, which
records where in arXiv:1606.09251 it is printed.

Error model (function 'covariance'): the published per-point error plus four
per-galaxy, fully correlated modes.  See the docstring there and
evals/galaxies/sparc-rotation-curves/README.md.
"""
import io
import math
import zipfile

import numpy as np
import yaml

KPC_M = 3.0856775814913673e19                 # exact (IAU 2012 au, parsec derived)
MSUN_G = 1.3271244e20 / 6.67430e-11           # kg, from IAU GM_sun and CODATA G (for unit conversion only)


def adopted(ctx):
    """{name: value} from data/sparc/adopted.yaml."""
    document = yaml.safe_load(ctx.data("sparc/adopted.yaml").read_text(encoding="utf-8"))
    values = {name: entry["value"] for name, entry in document["values"].items()}
    values["velocity_error_cut"] = document["selection_not_from_this_paper"]["velocity_error_cut"]["value"]
    values["upsilon_bulge"] = values["upsilon_disk"] * values["upsilon_bulge_over_disk"]
    return values


def read_sample(path):
    """Table 1 of Lelli+2016 -> {name: {...}}.

    The byte-by-byte header of the file does not match its rows (it is shifted),
    so rows are split on white space; every row has exactly 19 fields and no
    two fields touch (checked in evals/galaxies/tests/test_sparc_parsing.py).
    """
    lines = path.read_text().splitlines()
    start = max(index for index, line in enumerate(lines) if line.startswith("-----")) + 1
    sample = {}
    for line in lines[start:]:
        if not line.strip():
            continue
        fields = line.split()
        if len(fields) != 19:
            raise ValueError(f"SPARC sample row with {len(fields)} fields: {line!r}")
        sample[fields[0]] = {
            "hubble_type": int(fields[1]), "distance_mpc": float(fields[2]), "e_distance_mpc": float(fields[3]),
            "distance_method": int(fields[4]), "inclination_deg": float(fields[5]), "e_inclination_deg": float(fields[6]),
            "luminosity_1e9lsun": float(fields[7]), "e_luminosity_1e9lsun": float(fields[8]), "r_eff_kpc": float(fields[9]),
            "disk_scale_length_kpc": float(fields[11]), "hi_mass_1e9msun": float(fields[13]), "r_hi_kpc": float(fields[14]),
            "v_flat_kms": float(fields[15]), "e_v_flat_kms": float(fields[16]), "quality": int(fields[17]),
        }
    return sample


def read_bulges(path):
    """Bulges.mrt -> {name: bulge luminosity in 1e9 Lsun} (non-parametric decompositions)."""
    bulges = {}
    for line in path.read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        name, value = line.split()
        bulges[name] = float(value)
    return bulges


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


def components_squared(table, values):
    """(gas, disk, bulge) contributions to V_bar^2 in (km/s)^2; gas may be negative (outward pull)."""
    v_gas, v_disk, v_bulge = table[:, 3], table[:, 4], table[:, 5]
    return (v_gas * np.abs(v_gas), values["upsilon_disk"] * v_disk * np.abs(v_disk),
            values["upsilon_bulge"] * v_bulge * np.abs(v_bulge))


def baryonic_speed_squared(table, values):
    return sum(components_squared(table, values))


def error_modes(row, table, values):
    """Per-galaxy fully correlated *fractional* velocity modes, {name: array over radii}.

    inclination  data side.  V_obs = V_los / sin(inc), so dV/V = d(inc) / tan(inc), the
                 same at every radius (one inclination per galaxy; warps are not modelled).
    distance     input side.  At fixed angular size R ~ D and M ~ D^2, so the Newtonian
                 V_bar^2 ~ D and g_bar = V_bar^2 / R does not change: for Newton and for
                 any theory in which g_obs is a function of g_bar, dV/V = (1/2) dD/D at
                 every radius.
    disk, bulge  input side.  Each stellar component has its own mass-to-light ratio,
                 scattered by 'upsilon_scatter_dex' around the adopted value:
                 dV/V = (1/2) * (component share of V_bar^2 at that radius) * ln(10) * dex.
    gas          input side.  HI flux calibration: dV/V = (1/2) * gas share * fractional error.

    The factor 1/2 and the shares are the Newtonian response dlnV/dlnM.  A theory
    with V^4 ~ M (deep MOND) or with a dark halo responds less to the same change
    of baryonic mass, so this convention is generous to such theories and exact
    only for visible-matter Newton.  Doing it per theory needs the harness to
    measure each theory's own response; until then this is the stated convention.
    """
    inclination = math.radians(row["inclination_deg"])
    gas, disk, bulge = components_squared(table, values)
    total = np.abs(gas) + disk + bulge
    total = np.where(total > 0, total, 1.0)
    ones = np.ones(table.shape[0])
    dex = math.log(10.0) * values["upsilon_scatter_dex"]
    return {
        "inclination": ones * math.radians(row["e_inclination_deg"]) / math.tan(inclination),
        "distance": ones * 0.5 * row["e_distance_mpc"] / row["distance_mpc"],
        "disk": 0.5 * dex * disk / total,
        "bulge": 0.5 * dex * bulge / total,
        "gas": 0.5 * values["hi_mass_fractional_error"] * np.abs(gas) / total,
    }


def covariance(row, table, values):
    """Covariance of the observed speeds, (km/s)^2: diag(errV^2) + sum over modes of (f V)(f V)^T."""
    velocity, error = table[:, 1], table[:, 2]
    cov = np.diag(error ** 2)
    for fraction in error_modes(row, table, values).values():
        u = fraction * velocity
        cov = cov + np.outer(u, u)
    return cov


def galaxies(ctx, min_points=1):
    """Selected galaxies: [(name, sample row, table of selected points)], sorted by name."""
    values = adopted(ctx)
    sample = read_sample(ctx.data("sparc/SPARC_Lelli2016c.mrt"))
    bulges = read_bulges(ctx.data("sparc/Bulges.mrt"))
    curves = read_rotmod(ctx.data("sparc/Rotmod_LTG.zip"))
    chosen = []
    for name in sorted(curves):
        row = dict(sample[name], bulge_luminosity_1e9lsun=bulges[name])
        if row["quality"] > 2 or row["inclination_deg"] < 30.0:
            continue
        table = curves[name]
        keep = (table[:, 1] > 0) & (table[:, 2] / table[:, 1] <= values["velocity_error_cut"])
        table = table[keep]
        if table.shape[0] < min_points:
            continue
        chosen.append((name, row, table))
    return chosen


def inputs_of(row, table, values):
    """Everything a theory is told about one galaxy at the radii of 'table'."""
    return {
        "radius_kpc": table[:, 0].tolist(),
        "v_gas_kms": table[:, 3].tolist(),
        "v_disk_kms": table[:, 4].tolist(),
        "v_bulge_kms": table[:, 5].tolist(),
        "upsilon_disk": values["upsilon_disk"],
        "upsilon_bulge": values["upsilon_bulge"],
        "helium_factor": values["helium_factor"],
        "sb_disk_lsun_pc2": table[:, 6].tolist(),
        "sb_bulge_lsun_pc2": table[:, 7].tolist(),
        "distance_mpc": row["distance_mpc"],
        "inclination_deg": row["inclination_deg"],
        "luminosity_1e9lsun": row["luminosity_1e9lsun"],
        "bulge_luminosity_1e9lsun": row["bulge_luminosity_1e9lsun"],
        "disk_scale_length_kpc": row["disk_scale_length_kpc"],
        "hi_mass_1e9msun": row["hi_mass_1e9msun"],
        "hubble_type": row["hubble_type"],
    }
