"""Four epochs at which a drift of the fine-structure constant has been looked for: now, 1.8 and 4.5 billion
years ago, and along the lines of sight to quasars (two groups that disagree, combined with a scale factor)."""
import math

import yaml


def load(ctx):
    return yaml.safe_load(ctx.data("constants-drift/will2014_table1.yaml").read_text(encoding="utf-8"))


def combine_with_scale_factor(measurements):
    """Weighted mean of measurements [(value, sigma), ...]; when chi2 per degree of freedom exceeds one the
    error is multiplied by its square root (the Particle Data Group's procedure for discrepant results)."""
    weights = [1.0 / sigma ** 2 for _, sigma in measurements]
    mean = sum(w * value for w, (value, _) in zip(weights, measurements)) / sum(weights)
    sigma = 1.0 / math.sqrt(sum(weights))
    chi2 = sum(((value - mean) / s) ** 2 for value, s in measurements)
    dof = len(measurements) - 1
    scale = max(1.0, math.sqrt(chi2 / dof))
    return mean, sigma * scale, scale, chi2


def rows(ctx):
    """(id, redshift window, value, sigma, meta).  A limit L is scored as 0 +- L/2 (eval.yaml, theory_laden)."""
    data = load(ctx)
    table = {row["id"]: row for row in data["fine_structure_constant"]}
    out = []
    for name in ("clock-comparisons", "oklo-natural-reactor", "rhenium-187-meteorites"):
        row = table[name]
        out.append((name, row["redshift"], 0.0, row["limit_per_yr"] / 2.0, {"limit": row["limit_per_yr"], "method": row["method"]}))
    webb, others = table["quasar-spectra-webb"], table["quasar-spectra-others"]
    mean, sigma, scale, chi2 = combine_with_scale_factor([tuple(webb["value_per_yr"]), tuple(others["value_per_yr"])])
    window = [min(webb["redshift"][0], others["redshift"][0]), max(webb["redshift"][1], others["redshift"][1])]
    out.append(("quasar-spectra", window, mean, sigma,
                {"combined_from": [webb["value_per_yr"], others["value_per_yr"]], "scale_factor": scale, "chi2_of_the_two": chi2}))
    return out, data


def build(ctx):
    table, data = rows(ctx)
    hubble = float(data["hubble_constant_km_s_mpc"][0])
    cases = []
    for name, window, value, sigma, meta in table:
        cases.append({
            "id": name,
            "inputs": {"redshift_min": float(window[0]), "redshift_max": float(window[1]), "hubble_constant_km_s_mpc": hubble},
            "targets": {"alpha_dot_over_alpha_per_yr": value},
            "sigma": {"alpha_dot_over_alpha_per_yr": sigma},
            "meta": meta,
        })
    probes = [{"inputs": {"redshift_min": z, "redshift_max": z, "hubble_constant_km_s_mpc": hubble}} for z in (1.0, 6.0, 1100.0)]
    return {"cases": cases, "probe_inputs": probes}
