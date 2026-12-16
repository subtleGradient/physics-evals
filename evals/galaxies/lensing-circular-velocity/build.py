"""One case per lens sample (late or early type, one baryonic-mass bin): the circular speed implied by weak
lensing, averaged by the authors over 50 to 1000 kpc (Mistele et al. 2024, Table 2, rows 'R < 1000 kpc')."""
import math

import numpy as np
import yaml

R_MAX_KPC = 1000          # which rows of Table 2 are scored: the authors' column 'R < 1000 kpc'
SAMPLES = ("LTG", "ETG")   # statistically independent lens samples; the rows 'All' are their union and are not scored


def stellar_mass(baryonic_mass, sample, values):
    """Invert M_b = M_* (1 + gas fraction(M_*)) for the authors' scaling relations (their Eqs. 1-3) by bisection."""
    hot, cold, hydrogen = (values[key]["value"] for key in ("hot_gas_relation_etg", "cold_gas_relation_ltg", "hydrogen_fraction"))

    def total(stars):
        if sample == "ETG":
            fraction = 10.0 ** hot["log10_prefactor"] * stars ** hot["exponent"]
        else:
            x = hydrogen["constant"] - hydrogen["coefficient"] * (stars / hydrogen["mass_scale_msun"]) ** hydrogen["exponent"]
            fraction = (cold["prefactor"] * stars ** cold["exponent"] + cold["molecular_term"]) / x
        return stars * (1.0 + fraction)

    lo, hi = 1e-3 * baryonic_mass, baryonic_mass
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if total(mid) < baryonic_mass else (lo, mid)
    return math.sqrt(lo * hi)


def bin_centres_kpc(values):
    """Centres of the authors' logarithmic radial bins in kpc for their H0, checked against the printed ones."""
    grid = values["radial_bins"]["value"]
    h70 = values["hubble_constant_km_s_mpc"]["value"] / 70.0
    lo, hi, n = math.log10(grid["inner_edge_kpc_h70"] / h70), math.log10(grid["outer_edge_kpc_h70"] / h70), grid["number"]
    centres = lo + (np.arange(n) + 0.5) * (hi - lo) / n
    printed = values["table1_first_bin_centres_log10_kpc"]["value"]
    if np.max(np.abs(centres[:len(printed)] - printed)) > 0.011:
        raise ValueError("the radial grid does not reproduce the bin centres printed in Table 1")
    return 10.0 ** centres


def build(ctx):
    kids = ctx.pack_module("_kids")          # only for the constants GM_SUN and PC_M
    document = yaml.safe_load(ctx.data("mistele2024/paper_values.yaml").read_text(encoding="utf-8"))
    values = document["values"]
    rows = [row for row in document["table2"] if row["r_max_kpc"] == R_MAX_KPC and row["sample"] in SAMPLES]
    if len(rows) != 7:
        raise ValueError(f"expected 7 rows of Table 2, found {len(rows)}")

    # The radius at which a theory is asked for the speed: the geometric mean of the centres of the radial
    # bins that lie inside the authors' averaging range (equal weight per bin; the real weights are not published).
    centres = bin_centres_kpc(values)
    used = centres[(centres > values["vflat_inner_radius_kpc"]["value"]) & (centres < R_MAX_KPC)]
    radius_kpc = float(10.0 ** np.mean(np.log10(used)))

    # The 0.1 dex systematic on the mass acts on an INPUT.  As in galaxies/sparc-btfr it is moved to the speed
    # with the slope of the observed relation itself (least squares of log V on log M_b over these rows).
    slope = float(np.polyfit([row["log10_mb_msun"] for row in rows], np.log10([row["v_flat_kms"] for row in rows]), 1)[0])
    mass_term_dex = slope * values["mass_to_light_systematic_dex"]["value"]
    redshift = values["typical_lens_redshift"]["value"]
    edges = values["mass_bin_edges_log10_msun"]["value"]
    cases = []
    for row in rows:
        mass = 10.0 ** row["log10_mb_msun"]
        stars = stellar_mass(mass, row["sample"], values)
        mass_bin = int(np.searchsorted(edges, row["log10_mb_msun"]))      # 1..4
        v_baryon = math.sqrt(kids.GM_SUN * mass / (radius_kpc * 1e3 * kids.PC_M)) / 1e3
        sigma = math.hypot(row["e_v_flat_kms"], mass_term_dex * math.log(10.0) * row["v_flat_kms"])
        cases.append({
            "id": f"{row['sample'].lower()}-massbin-{mass_bin}",
            "inputs": {
                "stellar_mass_msun": stars,
                "gas_mass_msun": mass - stars,
                "radius_outer_kpc": radius_kpc,
                "v_baryon_outer_kms": v_baryon,
                "redshift": redshift,
            },
            "targets": {"v_flat_kms": row["v_flat_kms"]},
            "sigma": {"v_flat_kms": sigma},
            "meta": {"table2_row": row["row"], "sample": row["sample"], "log10_mb_msun": row["log10_mb_msun"],
                     "e_v_flat_statistical_kms": row["e_v_flat_kms"], "mass_term_dex": mass_term_dex, "slope_used": slope,
                     "radial_bins_averaged": int(len(used)), "bin_centres_kpc": [round(float(r), 1) for r in used],
                     "lenses": values["isolated_lens_counts"]["value"][row["sample"]][mass_bin - 1]},
        })
    return {"cases": cases}
