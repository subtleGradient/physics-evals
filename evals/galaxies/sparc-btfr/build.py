"""One case per galaxy: the flat rotation speed from the baryonic mass (Lelli et al. 2019)."""
import math

import numpy as np


def read_btfr(path):
    """BTFR_Lelli2019.mrt -> [{name, log_mb, e_log_mb, v_flat, e_v_flat}], white-space separated, 19 fields."""
    lines = path.read_text().splitlines()
    start = max(index for index, line in enumerate(lines) if line.startswith("-----")) + 1
    rows = []
    for line in lines[start:]:
        if not line.strip():
            continue
        fields = line.split()
        if len(fields) != 19:
            raise ValueError(f"BTFR row with {len(fields)} fields: {line!r}")
        rows.append({"name": fields[0], "log_mb": float(fields[1]), "e_log_mb": float(fields[2]),
                     "v_flat": float(fields[5]), "e_v_flat": float(fields[6])})
    return rows


def build(ctx):
    shared = ctx.pack_module()
    values = shared.adopted(ctx)
    sample = shared.read_sample(ctx.data("sparc/SPARC_Lelli2016c.mrt"))
    curves = shared.read_rotmod(ctx.data("sparc/Rotmod_LTG.zip"))
    rows = [row for row in read_btfr(ctx.data("sparc/BTFR_Lelli2019.mrt")) if row["v_flat"] > 0]
    # Mass errors act on the input.  They are moved to the data side with the slope of the
    # observed relation itself (direct least squares of log V on log M over these galaxies).
    log_m = np.array([row["log_mb"] for row in rows])
    log_v = np.log10([row["v_flat"] for row in rows])
    slope = float(np.polyfit(log_m, log_v, 1)[0])
    cases = []
    for row in rows:
        galaxy = sample[row["name"]]
        baryons = 10.0 ** row["log_mb"]
        gas = values["helium_factor"] * galaxy["hi_mass_1e9msun"] * 1e9
        stars = baryons - gas
        if stars <= 0:
            raise ValueError(f"{row['name']}: gas mass exceeds the tabulated baryonic mass")
        sigma_log = math.hypot(row["e_v_flat"] / (row["v_flat"] * math.log(10.0)), slope * row["e_log_mb"])
        cases.append({
            "id": row["name"],
            "inputs": {
                "stellar_mass_msun": stars,
                "gas_mass_msun": gas,
                "disk_scale_length_kpc": galaxy["disk_scale_length_kpc"],
                "radius_outer_kpc": float(curves[row["name"]][-1, 0]),
                "v_baryon_outer_kms": float(math.sqrt(max(shared.baryonic_speed_squared(curves[row["name"]][-1:], values)[0], 0.0))),
                "redshift": 0.0,
            },
            "targets": {"v_flat_kms": row["v_flat"]},
            "sigma": {"v_flat_kms": sigma_log * math.log(10.0) * row["v_flat"]},
            "meta": {"log_mb": row["log_mb"], "e_log_mb": row["e_log_mb"], "e_v_flat_kms": row["e_v_flat"],
                     "slope_used": slope},
        })
    return {"cases": cases}
