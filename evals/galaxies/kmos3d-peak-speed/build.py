"""One case per galaxy: the largest circular speed of a distant star-forming disc from its redshift, baryonic
mass and size (Uebler et al. 2017 table 3, sizes from the survey catalogue of Wisnioski et al. 2019).

The Tully-Fisher table carries no identifiers.  A galaxy is found in the catalogue by its redshift and its
stellar mass; the rule, the chance-coincidence rate of the rule and the checks are in README.md.  The error
model is in error_model() below and argued in README.md.  It was fixed before any row answered this eval, but AFTER
theories/fluid4d/derivations/11 had been run on the same galaxies (thin disc) and read by the author of this eval:
see selected_for in eval.yaml.
"""
import math

import numpy as np
import yaml
from scipy.integrate import quad
from scipy.special import i0, i1, k0, k1

from harness import constants as harness_constants

C, PARSEC, GM_SUN, ARCSEC = (float(harness_constants.CONSTANTS[name][0]) for name in ("c", "pc", "GM_sun", "arcsec"))
KPC = 1e3 * PARSEC
Z_TOLERANCE = 0.0015          # the two tables quote redshifts from different reductions: rms difference 0.0004
LOG_MASS_TOLERANCE = 0.005    # stellar masses identical at the precision of both tables (two decimals)


def read_tully_fisher(path):
    """Ubler2017_KMOS3D_TFR.tsv -> [{seq, z, log_mstar, log_mbar, v_circ_max, sigma0}] (135 rows of 6 fields)."""
    rows = []
    for line in path.read_text().splitlines():
        fields = line.split("\t")
        if len(fields) == 6 and fields[0].strip().isdigit():
            seq, z, log_mstar, log_mbar, speed, dispersion = (float(value) for value in fields)
            rows.append({"seq": int(seq), "z": z, "log_mstar": log_mstar, "log_mbar": log_mbar,
                         "v_circ_max": speed, "sigma0": dispersion})
    return rows


def read_catalogue(path):
    """Table 5 of Wisnioski2019_KMOS3D.tsv -> entries that have a KMOS redshift, a stellar mass and an H-band size."""
    lines = path.read_text().splitlines()
    start = next(index for index, line in enumerate(lines) if line.startswith("recno\tID\tField"))
    header = lines[start].split("\t")
    entries = []
    for line in lines[start + 3:]:
        fields = line.split("\t")
        if len(fields) != len(header):
            break                                        # end of table 5
        entry = dict(zip(header, (field.strip() for field in fields)))
        if entry["z"] and entry["M*"] and entry["ReffH"]:
            entries.append({"id": entry["ID"], "z": float(entry["z"]), "log_mstar": float(entry["M*"]),
                            "r_eff_arcsec": float(entry["ReffH"]),
                            "e_r_eff_arcsec": float(entry["e_ReffH"]) if entry["e_ReffH"] else 0.0,
                            "axis_ratio": float(entry["Q"]), "h_flag": int(entry["HFlag"]), "band": entry["Band"]})
    return entries


def candidates(row, catalogue, z_tolerance=Z_TOLERANCE, log_mass_tolerance=LOG_MASS_TOLERANCE):
    return [entry for entry in catalogue
            if abs(entry["z"] - row["z"]) <= z_tolerance and abs(entry["log_mstar"] - row["log_mstar"]) <= log_mass_tolerance]


def match(rows, catalogue, z_tolerance=Z_TOLERANCE, log_mass_tolerance=LOG_MASS_TOLERANCE):
    """[(row, entry)] for rows with exactly one candidate that no other row also claims; and the tally."""
    found = {row["seq"]: candidates(row, catalogue, z_tolerance, log_mass_tolerance) for row in rows}
    claims = {}
    for seq, entries in found.items():
        for entry in entries:
            claims.setdefault(entry["id"], []).append(seq)
    pairs, tally = [], {"matched": 0, "none": 0, "several": 0, "contested": 0}
    for row in rows:
        entries = found[row["seq"]]
        if not entries:
            tally["none"] += 1
        elif len(entries) > 1:
            tally["several"] += 1
        elif len(claims[entries[0]["id"]]) > 1:
            tally["contested"] += 1
        else:
            tally["matched"] += 1
            pairs.append((row, entries[0]))
    return pairs, tally


def angular_diameter_distance_m(z, hubble_km_s_mpc, omega_m):
    """Flat Lambda-CDM (the cosmology the paper used for its masses and sizes)."""
    hubble = hubble_km_s_mpc * 1e3 / (1e6 * PARSEC)
    integral = quad(lambda x: 1.0 / math.sqrt(omega_m * (1.0 + x) ** 3 + 1.0 - omega_m), 0.0, z)[0]
    return C / hubble * integral / (1.0 + z)


def half_light_radius_in_scale_lengths():
    """R_e / R_d of an exponential surface density: root of 1 - (1 + x) exp(-x) = 1/2 (1.678...)."""
    lo, hi = 1.0, 3.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if 1.0 - (1.0 + mid) * math.exp(-mid) < 0.5:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def thick_disc_speed_squared(x, axis_ratio):
    """Newtonian v^2 / (G M / R_d) at radius x = r / R_d in the mid-plane of an oblate spheroid of intrinsic axis
    ratio 'axis_ratio' whose face-on surface density is exponential (the paper's mass model: Noordermeer 2008, n = 1).

    The density is constant on spheroids m^2 = R^2 + z^2 / q^2.  Abel inversion of Sigma0 exp(-R / R_d) gives
    rho(m) = Sigma0 K0(m / R_d) / (pi q R_d), and the circular speed of such a body is
        v^2(R) = 4 pi G q Int_0^R rho(m) m^2 dm / sqrt(R^2 - e^2 m^2),   e^2 = 1 - q^2
    (Binney & Tremaine 2008, Eq. 2.132).  With M = 2 pi Sigma0 R_d^2 and e m = R sin(theta):
        v^2 = (2 G M / (pi R_d)) (1 / e) Int_0^asin(e) K0(t) t^2 d theta,   t = x sin(theta) / e.
    Checked in evals/galaxies/tests/test_kmos3d.py: q -> 0 gives Freeman's thin disc, q = 1 gives G M(<r) / r,
    and the peak for q = 0.25 is lower than Freeman's by an amount inside the paper's '3 to 8 per cent'.
    """
    eccentricity = math.sqrt(1.0 - axis_ratio ** 2)

    def integrand(theta):
        t = x * math.sin(theta) / eccentricity
        return float(k0(t)) * t * t if t > 0 else 0.0

    return 2.0 / math.pi / eccentricity * quad(integrand, 0.0, math.asin(eccentricity), limit=200)[0]


def freeman_speed_squared(x):
    """Thin exponential disc (Freeman 1970): v^2 / (G M / R_d) at x = r / R_d."""
    y = 0.5 * x
    return 2.0 * y * y * float(i0(y) * k0(y) - i1(y) * k1(y))


def error_model(row, entry, values):
    """1-sigma of log10(peak speed), independent from galaxy to galaxy; each term is argued in README.md.

    velocity   the paper's median propagated error (observed velocity, sigma0, 20% on the axis ratio = inclination)
    mass       the paper's average error on the baryonic mass, an INPUT, at the Newtonian response d log v / d log M = 1/2
    size       the catalogue's error on the effective radius, an INPUT, at the Newtonian response -1/2
    pressure   half of this galaxy's own pressure-support correction log10(v_circ / v_rot), Eq. (1) at r = 2.2 R_d
    bulge      the paper's bound on the mean effect of adding a bulge to the mass model
    """
    speed = row["v_circ_max"]
    peak = values["peak_radius_in_scale_lengths"]
    rotation_squared = speed ** 2 - values["pressure_support_coefficient"] * peak * row["sigma0"] ** 2
    terms = {
        "velocity": values["velocity_uncertainty_median_kms"] / (speed * math.log(10.0)),
        "mass": 0.5 * values["baryonic_mass_uncertainty_dex"],
        "size": 0.5 * entry["e_r_eff_arcsec"] / (entry["r_eff_arcsec"] * math.log(10.0)),
        "pressure": 0.5 * 0.5 * math.log10(speed ** 2 / rotation_squared),
        "bulge": math.log10(1.0 + values["bulge_effect_on_peak_speed_fraction"]),
    }
    terms["total"] = math.sqrt(sum(value ** 2 for value in terms.values()))
    return terms


def build(ctx):
    document = yaml.safe_load(ctx.data("kmos3d-ubler2017/peak_speed_values.yaml").read_text(encoding="utf-8"))
    values = {name: entry["value"] for name, entry in document["values"].items()}
    rows = read_tully_fisher(ctx.data("kmos3d-ubler2017/Ubler2017_KMOS3D_TFR.tsv"))
    catalogue = read_catalogue(ctx.data("kmos3d-wisnioski2019/Wisnioski2019_KMOS3D.tsv"))
    pairs, tally = match(rows, catalogue)
    loose = {row["seq"]: entry["id"] for row, entry in match(rows, catalogue, 0.001, 0.03)[0]}     # the rule of theories/fluid4d/derivations/11

    cosmology = values["cosmology"]
    ratio = half_light_radius_in_scale_lengths()
    peak = values["peak_radius_in_scale_lengths"]
    shape = thick_disc_speed_squared(peak, values["intrinsic_axis_ratio_q0"])       # v^2 / (G M / R_d) at 2.2 R_d
    cases = []
    for row, entry in pairs:
        distance = angular_diameter_distance_m(entry["z"], cosmology["H0_km_s_mpc"], cosmology["Omega_m"])
        r_eff_kpc = entry["r_eff_arcsec"] * ARCSEC * distance / KPC
        scale_length_kpc = r_eff_kpc / ratio
        stars, baryons = 10.0 ** row["log_mstar"], 10.0 ** row["log_mbar"]
        if baryons < stars:
            raise ValueError(f"row {row['seq']}: baryonic mass below stellar mass")
        v_baryon = math.sqrt(shape * GM_SUN * baryons / (scale_length_kpc * KPC)) / 1e3
        terms = error_model(row, entry, values)
        cases.append({
            "id": f"{row['seq']:03d}_{entry['id']}",
            "inputs": {
                "stellar_mass_msun": stars,
                "gas_mass_msun": baryons - stars,
                "disk_scale_length_kpc": scale_length_kpc,
                "radius_outer_kpc": peak * scale_length_kpc,
                "v_baryon_outer_kms": v_baryon,
                "redshift": row["z"],
            },
            "targets": {"v_flat_kms": row["v_circ_max"]},
            "sigma": {"v_flat_kms": terms["total"] * math.log(10.0) * row["v_circ_max"]},
            "meta": {"seq": row["seq"], "catalogue_id": entry["id"], "band": entry["band"], "h_flag": entry["h_flag"],
                     "axis_ratio": entry["axis_ratio"], "r_eff_kpc": r_eff_kpc, "log_mbar": row["log_mbar"],
                     "sigma0_kms": row["sigma0"], "sigma_log10_terms": terms,
                     "same_match_by_loose_rule": loose.get(row["seq"]) == entry["id"], "match_tally": tally},
        })
    return {"cases": cases}
